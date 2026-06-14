#!/usr/bin/env python3
"""Export, normalize, summarize, and validate local Sonar JVM rules.

This script is intentionally stdlib-only so the governance package can run in
new repositories before a Python dependency manager exists.
"""

from __future__ import annotations

import argparse
import base64
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import json
import logging
import os
from pathlib import Path
import ssl
import sys
from typing import Any
from urllib import error, parse, request
import xml.etree.ElementTree as ET


DEFAULT_LANGUAGES = ["java", "kotlin", "groovy", "scala"]
DEFAULT_LANGUAGE_KEYS = {
    "java": "java",
    "kotlin": "kotlin",
    "groovy": "grvy",
    "scala": "scala",
}
DEFAULT_RULES_DIR = Path(".ai-governance/sonar/default-rules")
DEFAULT_OUTPUT_DIR = Path(".ai-governance/sonar/rules")
PAGE_SIZE = 500


class ExportConfig:
    def __init__(
        self,
        source: str = "auto",
        languages: list[str] | None = None,
        output_dir: str | Path = DEFAULT_OUTPUT_DIR,
        default_rules_dir: str | Path = DEFAULT_RULES_DIR,
        sonar_url: str | None = None,
        token: str | None = None,
        project_key: str | None = None,
        profile_keys: list[str] | None = None,
        allow_fallback: bool = True,
        language_key_by_name: dict[str, str] | None = None,
        commands_run: list[str] | None = None,
    ) -> None:
        self.source = source
        self.languages = parse_languages(languages) if languages is not None else list(DEFAULT_LANGUAGES)
        self.output_dir = Path(output_dir)
        self.default_rules_dir = Path(default_rules_dir)
        self.sonar_url = sonar_url
        self.token = token
        self.project_key = project_key
        self.profile_keys = profile_keys or []
        self.allow_fallback = allow_fallback
        self.language_key_by_name = dict(DEFAULT_LANGUAGE_KEYS)
        self.explicit_language_key_by_name: dict[str, str] = {}
        if language_key_by_name:
            self.explicit_language_key_by_name = {
                str(key).lower(): str(value).lower() for key, value in language_key_by_name.items()
            }
            self.language_key_by_name.update(self.explicit_language_key_by_name)
        self.commands_run = commands_run or []


class SonarApiClient:
    def __init__(self, sonar_url: str, token: str, timeout: int = 30) -> None:
        self.sonar_url = sonar_url.rstrip("/")
        self.timeout = timeout
        token_bytes = f"{token}:".encode("utf-8")
        self.authorization = "Basic " + base64.b64encode(token_bytes).decode("ascii")

    def get_json(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        query = parse.urlencode({key: value for key, value in params.items() if value not in (None, "")})
        url = f"{self.sonar_url}{path}"
        if query:
            url = f"{url}?{query}"
        req = request.Request(url, headers={"Authorization": self.authorization, "Accept": "application/json"})
        try:
            with request.urlopen(req, timeout=self.timeout) as response:
                body = response.read().decode("utf-8")
        except error.HTTPError as exc:
            raise RuntimeError(f"SonarQube API returned HTTP {exc.code} for {path}") from exc
        except error.URLError as exc:
            reason = getattr(exc, "reason", exc)
            raise RuntimeError(f"SonarQube API connection failed for {path}: {reason}") from exc
        except ssl.SSLError as exc:
            raise RuntimeError(f"SonarQube API TLS failure for {path}: {exc}") from exc
        return json.loads(body)


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path: str | Path, value: Any) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: str | Path, value: str) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(value, encoding="utf-8")


def parse_languages(value: str | list[str] | None) -> list[str]:
    if value is None:
        return list(DEFAULT_LANGUAGES)
    if isinstance(value, list):
        parts = value
    else:
        parts = value.split(",")
    result = [part.strip().lower() for part in parts if part and part.strip()]
    return result or list(DEFAULT_LANGUAGES)


def parse_profile_keys(values: list[str] | None) -> list[str]:
    keys: list[str] = []
    for value in values or []:
        keys.extend(part.strip() for part in value.split(",") if part.strip())
    return keys


def redact_text(text: str, secrets: list[str] | tuple[str, ...]) -> str:
    redacted = text
    for secret in secrets:
        if secret:
            redacted = redacted.replace(secret, "[REDACTED]")
    return redacted


def redact_internal_url(url: str | None) -> str:
    if not url:
        return ""
    parsed = parse.urlparse(url)
    host = parsed.hostname or ""
    if "sonarsource.com" in host or "sonarcloud.io" in host:
        return "public"
    return "redacted-internal"


def language_key_reverse(language_key_by_name: dict[str, str]) -> dict[str, str]:
    reverse = {value: key for key, value in language_key_by_name.items()}
    for language in language_key_by_name:
        reverse.setdefault(language, language)
    return reverse


def canonical_language(raw_rule: dict[str, Any], language_key_by_name: dict[str, str]) -> str:
    raw_language = raw_rule.get("language") or raw_rule.get("lang")
    if not raw_language and ":" in str(raw_rule.get("key", "")):
        raw_language = str(raw_rule["key"]).split(":", 1)[0]
    raw_language = str(raw_language or "").lower()
    reverse = language_key_reverse(language_key_by_name)
    return reverse.get(raw_language, raw_language)


def canonical_language_name_from_api(item: dict[str, Any]) -> str:
    key = str(item.get("key") or item.get("language") or "").strip().lower()
    name = str(item.get("name") or "").strip().lower()
    aliases = {
        "java": "java",
        "kotlin": "kotlin",
        "groovy": "groovy",
        "grvy": "groovy",
        "scala": "scala",
    }
    return aliases.get(name) or aliases.get(key) or ""


def resolve_internal_language_keys(client: Any, config: ExportConfig) -> list[str]:
    warnings: list[str] = []
    try:
        payload = client.get_json("/api/languages/list", {})
    except Exception:
        warnings.append("Internal language key detection failed; default and explicit language key mappings were used.")
        return warnings

    for item in payload.get("languages", []):
        if not isinstance(item, dict):
            continue
        canonical = canonical_language_name_from_api(item)
        detected_key = str(item.get("key") or item.get("language") or "").strip().lower()
        if not canonical or canonical not in config.languages or not detected_key:
            continue
        if canonical in config.explicit_language_key_by_name:
            continue
        config.language_key_by_name[canonical] = detected_key
    return warnings


def normalize_params(raw: Any) -> dict[str, Any]:
    if isinstance(raw, dict):
        return raw
    if isinstance(raw, list):
        result: dict[str, Any] = {}
        for item in raw:
            if isinstance(item, dict) and item.get("key"):
                result[str(item["key"])] = item.get("value", item.get("defaultValue"))
        return result
    return {}


def normalize_tags(raw_rule: dict[str, Any]) -> list[str]:
    tags = raw_rule.get("tags")
    if tags is None:
        tags = raw_rule.get("sysTags")
    if isinstance(tags, list):
        return [str(tag) for tag in tags]
    return []


def description_for(raw_rule: dict[str, Any]) -> str:
    for key in ("agent_summary", "mdDesc", "htmlDesc", "description"):
        value = raw_rule.get(key)
        if isinstance(value, str) and value.strip():
            return " ".join(value.replace("\n", " ").split())
    return f"Follow Sonar rule {raw_rule.get('key', '')}: {raw_rule.get('name', '')}."


def normalize_rules(
    raw_rules: list[dict[str, Any]],
    source_type: str,
    languages: list[str],
    language_key_by_name: dict[str, str] | None = None,
    sonar_url: str | None = None,
    project_key: str | None = None,
    profile_key: str | None = None,
) -> dict[str, Any]:
    keys = dict(DEFAULT_LANGUAGE_KEYS)
    if language_key_by_name:
        keys.update(language_key_by_name)
    requested = set(parse_languages(languages))
    normalized_rules: list[dict[str, Any]] = []

    for raw_rule in raw_rules:
        language = canonical_language(raw_rule, keys)
        if requested and language not in requested:
            continue
        severity = str(raw_rule.get("severity") or "INFO").upper()
        rule_key = str(raw_rule.get("key") or "")
        name = str(raw_rule.get("name") or rule_key)
        summary = description_for(raw_rule)
        normalized_rules.append(
            {
                "key": rule_key,
                "language": language,
                "name": name,
                "severity": severity,
                "type": str(raw_rule.get("type") or "CODE_SMELL").upper(),
                "tags": normalize_tags(raw_rule),
                "params": normalize_params(raw_rule.get("params")),
                "active": bool(raw_rule.get("active", True)),
                "agent_summary": str(raw_rule.get("agent_summary") or summary[:280]),
                "bad_pattern": str(raw_rule.get("bad_pattern") or f"Code that violates {rule_key}: {name}."),
                "good_pattern": str(raw_rule.get("good_pattern") or f"Code that satisfies {rule_key} while preserving behavior."),
                "fix_strategy": str(
                    raw_rule.get("fix_strategy")
                    or "Make the smallest semantic-preserving change and run relevant verification."
                ),
                "false_positive_note": str(
                    raw_rule.get("false_positive_note")
                    or "Do not fix blindly when the rule conflicts with verified business behavior."
                ),
                "must_fix_for_new_code": bool(raw_rule.get("must_fix_for_new_code", severity in {"BLOCKER", "CRITICAL", "MAJOR"})),
            }
        )

    normalized_rules.sort(key=lambda item: (item["language"], item["key"]))
    return {
        "source": {
            "source_type": source_type,
            "sonar_url": "public" if source_type == "public-default" else redact_internal_url(sonar_url),
            "project_key": project_key,
            "profile_key": profile_key,
            "language": ",".join(parse_languages(languages)),
            "synced_at": now_iso(),
        },
        "rules": normalized_rules,
    }


def grouped_rules(normalized: dict[str, Any], field: str) -> dict[str, list[dict[str, Any]]]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rule in normalized.get("rules", []):
        groups[str(rule.get(field, "unknown"))].append(rule)
    return {key: values for key, values in sorted(groups.items())}


def counts_by_field(normalized: dict[str, Any], field: str) -> dict[str, int]:
    return dict(sorted(Counter(str(rule.get(field, "unknown")) for rule in normalized.get("rules", [])).items()))


def render_rules_summary(normalized: dict[str, Any]) -> str:
    lines = [
        "# Sonar Rules Summary",
        "",
        f"Source: `{normalized.get('source', {}).get('source_type', 'unknown')}`",
        "",
    ]
    for language, rules in grouped_rules(normalized, "language").items():
        lines.extend([f"## {language.title()}", ""])
        for rule in rules:
            lines.extend(
                [
                    f"### {rule['key']} - {rule['name']}",
                    "",
                    f"- Severity: `{rule['severity']}`",
                    f"- Type: `{rule['type']}`",
                    f"- Summary: {rule['agent_summary']}",
                    f"- Avoid: {rule['bad_pattern']}",
                    f"- Prefer: {rule['good_pattern']}",
                    f"- Fix strategy: {rule['fix_strategy']}",
                    f"- False positive note: {rule['false_positive_note']}",
                    "",
                ]
            )
    return "\n".join(lines).rstrip() + "\n"


def render_high_risk_rules(normalized: dict[str, Any]) -> str:
    high = [rule for rule in normalized.get("rules", []) if rule.get("severity") in {"BLOCKER", "CRITICAL", "MAJOR"}]
    lines = ["# High-Risk Sonar Rules", ""]
    for rule in high:
        lines.append(f"- `{rule['key']}` [{rule['language']}/{rule['severity']}]: {rule['agent_summary']}")
    if not high:
        lines.append("No high-risk rules are present in this rule pack.")
    return "\n".join(lines) + "\n"


def render_fix_patterns(normalized: dict[str, Any]) -> str:
    lines = ["# Sonar Fix Patterns", ""]
    for language, rules in grouped_rules(normalized, "language").items():
        lines.extend([f"## {language.title()}", ""])
        for rule in rules:
            lines.append(f"- `{rule['key']}`: {rule['fix_strategy']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_rule_outputs(
    normalized: dict[str, Any],
    raw_payload: dict[str, Any],
    out_dir: Path,
    source_type: str,
    sync_mode: str,
    warnings: list[str] | None = None,
    fallback_used: bool = False,
    fallback_reason: str = "",
    commands_run: list[str] | None = None,
    profile_keys_used: list[str] | None = None,
) -> dict[str, Any]:
    raw_name = "internal.raw.json" if source_type == "internal" else "public-default.raw.json"
    write_json(out_dir / "raw" / raw_name, raw_payload)
    write_json(out_dir / "normalized" / "active-rules.json", normalized)
    write_json(out_dir / "normalized" / "active-rules.by-language.json", grouped_rules(normalized, "language"))
    write_json(out_dir / "normalized" / "active-rules.by-severity.json", grouped_rules(normalized, "severity"))
    write_text(out_dir / "distilled" / "sonar-rules-summary.md", render_rules_summary(normalized))
    write_text(out_dir / "distilled" / "high-risk-rules.md", render_high_risk_rules(normalized))
    write_text(out_dir / "distilled" / "sonar-fix-patterns.md", render_fix_patterns(normalized))

    report = {
        "source_type": source_type,
        "sync_mode": sync_mode,
        "languages_requested": parse_languages(normalized.get("source", {}).get("language", "")),
        "languages_resolved": sorted(counts_by_field(normalized, "language")),
        "rule_counts_by_language": counts_by_field(normalized, "language"),
        "rule_counts_by_severity": counts_by_field(normalized, "severity"),
        "profile_keys_used": profile_keys_used or [],
        "fallback": {"used": fallback_used, "reason": fallback_reason},
        "warnings": warnings or [],
        "timestamp": now_iso(),
        "commands_run": commands_run or [],
        "secrets_redacted": True,
    }
    write_json(out_dir / "evidence" / "sync-report.json", report)
    write_text(out_dir / "evidence" / "sync-report.md", render_sync_report(report))
    return report


def render_sync_report(report: dict[str, Any]) -> str:
    lines = [
        "# Sonar Rules Sync Report",
        "",
        f"- Source type: `{report['source_type']}`",
        f"- Sync mode: `{report['sync_mode']}`",
        f"- Languages requested: `{', '.join(report['languages_requested'])}`",
        f"- Languages resolved: `{', '.join(report['languages_resolved'])}`",
        f"- Profile keys used: `{', '.join(report['profile_keys_used']) or 'None'}`",
        f"- Fallback used: `{report['fallback']['used']}`",
        f"- Fallback reason: {report['fallback']['reason'] or 'None'}",
        f"- Timestamp: `{report['timestamp']}`",
        "",
        "## Rule Counts By Language",
        "",
    ]
    for key, value in report["rule_counts_by_language"].items():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Rule Counts By Severity", ""])
    for key, value in report["rule_counts_by_severity"].items():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Warnings", ""])
    for warning in report.get("warnings", []):
        lines.append(f"- {warning}")
    if not report.get("warnings"):
        lines.append("- None")
    lines.extend(["", "## Commands Run", ""])
    for command in report.get("commands_run", []):
        lines.append(f"- `{command}`")
    if not report.get("commands_run"):
        lines.append("- None recorded")
    lines.append("")
    return "\n".join(lines)


def load_default_rules(default_rules_dir: Path, languages: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    normalized_path = default_rules_dir / "public-jvm-rules.normalized.json"
    raw_path = default_rules_dir / "public-jvm-rules.raw.json"
    if normalized_path.exists():
        normalized = read_json(normalized_path)
        raw_payload = read_json(raw_path) if raw_path.exists() else {"rules": normalized.get("rules", [])}
    elif raw_path.exists():
        raw_payload = read_json(raw_path)
        normalized = normalize_rules(raw_payload.get("rules", []), "public-default", languages)
    else:
        raise RuntimeError(f"No public default rules found in {default_rules_dir}")
    if languages:
        normalized = normalize_rules(normalized.get("rules", []), "public-default", languages)
    return normalized, raw_payload


def split_tags(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if not isinstance(value, str):
        return []
    raw = value.replace(";", ",")
    return [part.strip() for part in raw.split(",") if part.strip()]


def snapshot_format_for(input_path: Path) -> str:
    suffix = input_path.suffix.lower()
    if suffix == ".json":
        return "json"
    if suffix == ".xml":
        return "xml"
    if suffix == ".csv":
        return "csv"
    raise RuntimeError(f"Unsupported public snapshot format: {input_path.suffix}")


def read_public_snapshot(input_path: Path) -> tuple[dict[str, Any], str]:
    snapshot_format = snapshot_format_for(input_path)
    if snapshot_format == "json":
        return read_json(input_path), snapshot_format
    if snapshot_format == "csv":
        with input_path.open(newline="", encoding="utf-8") as handle:
            rules = []
            for row in csv.DictReader(handle):
                item = {key: value for key, value in row.items() if value not in (None, "")}
                if "tags" in item:
                    item["tags"] = split_tags(item["tags"])
                rules.append(item)
        return {"source": "prepared-public-sonar-jvm-csv-snapshot", "rules": rules}, snapshot_format

    root = ET.parse(input_path).getroot()
    rules = []
    for rule_node in root.findall(".//rule"):
        item = dict(rule_node.attrib)
        if "tags" in item:
            item["tags"] = split_tags(item["tags"])
        for child in list(rule_node):
            if child.text and child.text.strip():
                item[child.tag] = " ".join(child.text.split())
        rules.append(item)
    languages = split_tags(root.attrib.get("languages", ""))
    snapshot = {
        "source": root.attrib.get("source", "prepared-public-sonar-jvm-xml-snapshot"),
        "languages": languages,
        "rules": rules,
    }
    return snapshot, snapshot_format


def import_public_snapshot(input_path: Path, out_dir: Path, languages: list[str] | None = None) -> dict[str, Any]:
    snapshot, snapshot_format = read_public_snapshot(input_path)
    selected_languages = parse_languages(languages or snapshot.get("languages") or DEFAULT_LANGUAGES)
    normalized = normalize_rules(snapshot.get("rules", []), "public-default", selected_languages)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_json(out_dir / "public-jvm-rules.raw.json", snapshot)
    write_json(out_dir / "public-jvm-rules.normalized.json", normalized)
    write_text(out_dir / "public-jvm-rules.summary.md", render_rules_summary(normalized))
    metadata = {
        "source": snapshot.get("source", "prepared-public-sonar-jvm-snapshot"),
        "snapshot_format": snapshot_format,
        "snapshot_input": str(input_path),
        "provenance": snapshot.get("provenance", {}),
        "generated_at": now_iso(),
        "languages": sorted(counts_by_field(normalized, "language")),
        "rule_count": len(normalized["rules"]),
        "counts_by_language": counts_by_field(normalized, "language"),
        "counts_by_severity": counts_by_field(normalized, "severity"),
        "normal_development_requires_public_internet": False,
    }
    write_json(out_dir / "metadata.json", metadata)
    return metadata


def fetch_paginated(fetch_page: Any, item_key: str, page_size: int = PAGE_SIZE) -> list[dict[str, Any]]:
    page = 1
    items: list[dict[str, Any]] = []
    while True:
        payload = fetch_page(page, page_size)
        page_items = list(payload.get(item_key, []))
        items.extend(page_items)
        paging = payload.get("paging") or {}
        total = int(paging.get("total", len(items)))
        current_page_size = int(paging.get("pageSize", page_size))
        if len(items) >= total or not page_items:
            break
        page += 1
        if current_page_size <= 0:
            break
    return items


def resolve_profile_keys(client: Any, config: ExportConfig) -> tuple[list[str], dict[str, str], list[str]]:
    warnings: list[str] = []
    profile_by_language: dict[str, str] = {}
    if not config.project_key:
        if config.profile_keys:
            return config.profile_keys, profile_by_language, warnings
        warnings.append("No project key provided; internal export will query language rules without project profile activation.")
        return [], profile_by_language, warnings

    try:
        payload = client.get_json("/api/qualityprofiles/search", {"project": config.project_key})
    except Exception:
        if config.profile_keys:
            warnings.append("Project quality profile lookup failed; explicit profile keys were used.")
            return config.profile_keys, profile_by_language, warnings
        raise
    for profile in payload.get("profiles", []):
        language = canonical_language(profile, config.language_key_by_name)
        if language in config.languages and profile.get("key"):
            profile_by_language[language] = str(profile["key"])
    if profile_by_language:
        return list(profile_by_language.values()), profile_by_language, warnings
    if config.profile_keys:
        warnings.append("No project quality profiles were resolved; explicit profile keys were used.")
        return config.profile_keys, profile_by_language, warnings
    warnings.append("No project quality profiles were resolved; internal export will query language rules without profile activation.")
    return list(profile_by_language.values()), profile_by_language, warnings


def export_internal_rules(config: ExportConfig, client: Any | None = None) -> dict[str, Any]:
    if not config.sonar_url or not config.token:
        raise RuntimeError("Internal SonarQube export requires sonar URL and token environment variable.")
    client = client or SonarApiClient(config.sonar_url, config.token)
    warnings = resolve_internal_language_keys(client, config)
    _profile_keys_available, profile_by_language, profile_warnings = resolve_profile_keys(client, config)
    warnings.extend(profile_warnings)
    raw_rules: list[dict[str, Any]] = []
    profile_keys_used: list[str] = []

    for language in config.languages:
        language_key = config.language_key_by_name.get(language, language)
        profile_keys = [profile_by_language[language]] if language in profile_by_language else config.profile_keys
        if not profile_keys:
            profile_keys = [None]
        for profile_key in profile_keys:
            if profile_key and profile_key not in profile_keys_used:
                profile_keys_used.append(profile_key)

            def fetch_page(page: int, page_size: int, lang_key: str = language_key, qprofile: str | None = profile_key) -> dict[str, Any]:
                params = {
                    "languages": lang_key,
                    "activation": "true" if qprofile else None,
                    "qprofile": qprofile,
                    "p": page,
                    "ps": page_size,
                }
                return client.get_json("/api/rules/search", params)

            raw_rules.extend(fetch_paginated(fetch_page, "rules", PAGE_SIZE))

    normalized = normalize_rules(
        raw_rules,
        "internal",
        config.languages,
        config.language_key_by_name,
        sonar_url=config.sonar_url,
        project_key=config.project_key,
        profile_key=",".join(profile_keys_used) if profile_keys_used else None,
    )
    if not normalized["rules"]:
        raise RuntimeError("Internal SonarQube export returned no usable rules.")
    return write_rule_outputs(
        normalized,
        {"rules": raw_rules},
        config.output_dir,
        "internal",
        config.source,
        warnings=warnings,
        profile_keys_used=profile_keys_used,
        commands_run=config.commands_run,
    )


def export_public_rules(
    config: ExportConfig,
    fallback_used: bool = False,
    fallback_reason: str = "",
    warnings: list[str] | None = None,
) -> dict[str, Any]:
    normalized, raw_payload = load_default_rules(config.default_rules_dir, config.languages)
    if not normalized["rules"]:
        raise RuntimeError("Public default rule pack contains no usable rules.")
    return write_rule_outputs(
        normalized,
        raw_payload,
        config.output_dir,
        "public-default",
        config.source,
        warnings=warnings,
        fallback_used=fallback_used,
        fallback_reason=fallback_reason,
        commands_run=config.commands_run,
    )


def internal_config_complete(config: ExportConfig) -> bool:
    return bool(config.sonar_url and config.token and (config.project_key or config.profile_keys))


def export_rules(config: ExportConfig, client: Any | None = None) -> dict[str, Any]:
    if config.source == "public":
        return export_public_rules(config)
    if config.source == "internal":
        return export_internal_rules(config, client=client)
    if config.source != "auto":
        raise RuntimeError(f"Unsupported source: {config.source}")

    if internal_config_complete(config):
        try:
            return export_internal_rules(config, client=client)
        except Exception as exc:
            if not config.allow_fallback:
                raise
            return export_public_rules(
                config,
                fallback_used=True,
                fallback_reason=f"Internal sync unavailable: {exc}",
                warnings=["Internal sync failed; public default fallback was used."],
            )
    if config.allow_fallback:
        return export_public_rules(
            config,
            fallback_used=True,
            fallback_reason="Internal SonarQube configuration is incomplete.",
            warnings=["Internal configuration is incomplete; public default fallback was used."],
        )
    raise RuntimeError("Auto mode requires complete internal configuration when fallback is disabled.")


def validate_rules_dir(rules_dir: Path) -> list[str]:
    errors: list[str] = []
    active_path = rules_dir / "normalized" / "active-rules.json"
    by_language_path = rules_dir / "normalized" / "active-rules.by-language.json"
    by_severity_path = rules_dir / "normalized" / "active-rules.by-severity.json"
    summary_path = rules_dir / "distilled" / "sonar-rules-summary.md"
    high_risk_path = rules_dir / "distilled" / "high-risk-rules.md"
    fix_patterns_path = rules_dir / "distilled" / "sonar-fix-patterns.md"
    sync_json_path = rules_dir / "evidence" / "sync-report.json"
    sync_md_path = rules_dir / "evidence" / "sync-report.md"

    required_paths = [
        active_path,
        by_language_path,
        by_severity_path,
        summary_path,
        high_risk_path,
        fix_patterns_path,
        sync_json_path,
        sync_md_path,
    ]
    for path in required_paths:
        if not path.exists():
            errors.append(f"Missing {path}")
    if not active_path.exists():
        return errors
    try:
        active = read_json(active_path)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {active_path}: {exc}"]

    source_type = str(active.get("source", {}).get("source_type", ""))
    raw_name = "internal.raw.json" if source_type == "internal" else "public-default.raw.json"
    raw_path = rules_dir / "raw" / raw_name
    if not raw_path.exists():
        errors.append(f"Missing {raw_path}")

    rules = active.get("rules", [])
    if not rules:
        errors.append("No usable rules found.")
    required_rule_fields = (
        "key",
        "language",
        "name",
        "severity",
        "type",
        "tags",
        "params",
        "active",
        "agent_summary",
        "bad_pattern",
        "good_pattern",
        "fix_strategy",
        "false_positive_note",
        "must_fix_for_new_code",
    )
    for index, rule in enumerate(rules):
        for field in required_rule_fields:
            if field not in rule or rule.get(field) in (None, ""):
                errors.append(f"Rule at index {index} is missing `{field}`.")

    def load_generated_json(path: Path) -> Any:
        try:
            return read_json(path)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}")
            return None

    if by_language_path.exists():
        by_language = load_generated_json(by_language_path)
        if by_language is not None and by_language != grouped_rules(active, "language"):
            errors.append(f"{by_language_path} is stale or inconsistent with active-rules.json.")
    if by_severity_path.exists():
        by_severity = load_generated_json(by_severity_path)
        if by_severity is not None and by_severity != grouped_rules(active, "severity"):
            errors.append(f"{by_severity_path} is stale or inconsistent with active-rules.json.")

    if summary_path.exists() and rules:
        summary = summary_path.read_text(encoding="utf-8")
        if str(rules[0]["key"]) not in summary:
            errors.append(f"{summary_path} does not mention active rule {rules[0]['key']}.")
    high_risk_rules = [rule for rule in rules if rule.get("severity") in {"BLOCKER", "CRITICAL", "MAJOR"}]
    if high_risk_path.exists() and high_risk_rules:
        high_risk = high_risk_path.read_text(encoding="utf-8")
        if str(high_risk_rules[0]["key"]) not in high_risk:
            errors.append(f"{high_risk_path} does not mention high-risk rule {high_risk_rules[0]['key']}.")
    if fix_patterns_path.exists() and rules:
        fix_patterns = fix_patterns_path.read_text(encoding="utf-8")
        if str(rules[0]["key"]) not in fix_patterns:
            errors.append(f"{fix_patterns_path} does not mention active rule {rules[0]['key']}.")

    if sync_json_path.exists():
        sync_report = load_generated_json(sync_json_path)
        if isinstance(sync_report, dict):
            if sync_report.get("rule_counts_by_language") != counts_by_field(active, "language"):
                errors.append(f"{sync_json_path} language counts do not match active-rules.json.")
            if sync_report.get("rule_counts_by_severity") != counts_by_field(active, "severity"):
                errors.append(f"{sync_json_path} severity counts do not match active-rules.json.")
            expected_languages = sorted(counts_by_field(active, "language"))
            if sorted(sync_report.get("languages_resolved", [])) != expected_languages:
                errors.append(f"{sync_json_path} languages_resolved does not match active-rules.json.")
    if sync_md_path.exists() and rules:
        sync_md = sync_md_path.read_text(encoding="utf-8")
        if "Rule Counts By Language" not in sync_md:
            errors.append(f"{sync_md_path} is missing rule count evidence.")
    return errors


def summarize_rules_dir(rules_dir: Path) -> None:
    active = read_json(rules_dir / "normalized" / "active-rules.json")
    write_text(rules_dir / "distilled" / "sonar-rules-summary.md", render_rules_summary(active))
    write_text(rules_dir / "distilled" / "high-risk-rules.md", render_high_risk_rules(active))
    write_text(rules_dir / "distilled" / "sonar-fix-patterns.md", render_fix_patterns(active))


def load_config(path: Path | None) -> dict[str, Any]:
    if not path:
        return {}
    return read_json(path)


def config_from_args(args: argparse.Namespace) -> ExportConfig:
    file_config = load_config(Path(args.config)) if getattr(args, "config", None) else {}
    internal = file_config.get("internal", {})
    source = args.source or file_config.get("mode", "auto")
    languages = parse_languages(args.languages or file_config.get("languages"))
    output_dir = args.out_dir or file_config.get("output_dir") or DEFAULT_OUTPUT_DIR
    default_rules_dir = args.default_rules_dir or file_config.get("public_default_rules_dir") or DEFAULT_RULES_DIR

    sonar_url = args.sonar_url
    if not sonar_url and internal.get("sonar_url_env"):
        sonar_url = os.environ.get(str(internal["sonar_url_env"]))
    token_env = args.token_env or internal.get("token_env")
    token = os.environ.get(str(token_env)) if token_env else None
    project_key = args.project_key
    if not project_key and internal.get("project_key_env"):
        project_key = os.environ.get(str(internal["project_key_env"]))
    profile_keys = parse_profile_keys(args.profile_key) or list(internal.get("profile_keys") or [])

    if args.allow_fallback:
        allow_fallback = True
    elif args.no_fallback:
        allow_fallback = False
    else:
        allow_fallback = bool(internal.get("allow_fallback_to_public_default", True))

    language_key_by_name = dict(file_config.get("language_key_overrides") or {})
    return ExportConfig(
        source=source,
        languages=languages,
        output_dir=output_dir,
        default_rules_dir=default_rules_dir,
        sonar_url=sonar_url,
        token=token,
        project_key=project_key,
        profile_keys=profile_keys,
        allow_fallback=allow_fallback,
        language_key_by_name=language_key_by_name,
    )


def add_common_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--source", choices=("public", "internal", "auto"))
    parser.add_argument("--sonar-url")
    parser.add_argument("--token-env")
    parser.add_argument("--project-key")
    parser.add_argument("--profile-key", action="append")
    parser.add_argument("--languages")
    parser.add_argument("--config")
    parser.add_argument("--out-dir")
    parser.add_argument("--default-rules-dir")
    parser.add_argument("--allow-fallback", action="store_true")
    parser.add_argument("--no-fallback", action="store_true")
    parser.add_argument("--log-level", default="WARNING")


def cmd_export(args: argparse.Namespace) -> int:
    config = config_from_args(args)
    invocation = "python scripts/sonar_export_rules.py " + " ".join(sys.argv[1:])
    invocation = redact_text(invocation, [config.token or "", config.sonar_url or ""])
    config.commands_run = [invocation]
    try:
        export_rules(config)
    except Exception as exc:
        logging.error("%s", redact_text(str(exc), [config.token or ""]))
        return 1
    return 0


def cmd_import_public_snapshot(args: argparse.Namespace) -> int:
    try:
        import_public_snapshot(Path(args.input), Path(args.out_dir), parse_languages(args.languages))
    except Exception as exc:
        logging.error("%s", exc)
        return 1
    return 0


def cmd_refresh_public(args: argparse.Namespace) -> int:
    out_dir = Path(args.out_dir or DEFAULT_RULES_DIR)
    input_path = Path(args.input) if args.input else out_dir / "public-jvm-rules.raw.json"
    if not input_path.exists():
        logging.error(
            "Live public rule download is not implemented; provide --input or run import-public-snapshot with a prepared snapshot."
        )
        return 1
    return cmd_import_public_snapshot(
        argparse.Namespace(input=str(input_path), out_dir=str(out_dir), languages=args.languages)
    )


def cmd_summarize(args: argparse.Namespace) -> int:
    try:
        summarize_rules_dir(Path(args.rules_dir))
    except Exception as exc:
        logging.error("%s", exc)
        return 1
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    errors = validate_rules_dir(Path(args.rules_dir))
    if errors:
        for item in errors:
            print(item, file=sys.stderr)
        return 1
    print("Sonar rules validation PASS")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Export and normalize local Sonar JVM rules")
    sub = parser.add_subparsers(dest="command", required=True)

    export = sub.add_parser("export", help="export public, internal, or auto-selected rules")
    add_common_args(export)
    export.set_defaults(func=cmd_export)

    refresh = sub.add_parser("refresh-public", help="refresh public default rules from a prepared snapshot")
    refresh.add_argument("--input")
    refresh.add_argument("--out-dir", default=str(DEFAULT_RULES_DIR))
    refresh.add_argument("--languages")
    refresh.add_argument("--log-level", default="WARNING")
    refresh.set_defaults(func=cmd_refresh_public)

    importer = sub.add_parser("import-public-snapshot", help="import a prepared public Sonar rules snapshot")
    importer.add_argument("--input", required=True)
    importer.add_argument("--out-dir", required=True)
    importer.add_argument("--languages")
    importer.add_argument("--log-level", default="WARNING")
    importer.set_defaults(func=cmd_import_public_snapshot)

    summarize = sub.add_parser("summarize", help="regenerate distilled Markdown summaries")
    summarize.add_argument("--rules-dir", required=True)
    summarize.add_argument("--log-level", default="WARNING")
    summarize.set_defaults(func=cmd_summarize)

    validate = sub.add_parser("validate", help="validate generated normalized rules")
    validate.add_argument("--rules-dir", required=True)
    validate.add_argument("--log-level", default="WARNING")
    validate.set_defaults(func=cmd_validate)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    logging.basicConfig(level=getattr(logging, str(getattr(args, "log_level", "WARNING")).upper(), logging.WARNING))
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
