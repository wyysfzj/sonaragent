#!/usr/bin/env python3
"""Pull SonarQube issues to JSON and Markdown.

Supports a fixture mode for local tests and a live mode for parameterized
internal SonarQube instances. Tokens are read from environment variables only.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import sys
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sonar_export_rules import (
    DEFAULT_LANGUAGE_KEYS,
    SonarApiClient,
    fetch_paginated,
    language_key_reverse,
    read_json,
    redact_text,
    write_json,
    write_text,
)


def split_csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [part.strip() for part in value.split(",") if part.strip()]


def parse_language_key_overrides(value: str | None) -> dict[str, str]:
    mapping = dict(DEFAULT_LANGUAGE_KEYS)
    for item in split_csv(value):
        if "=" not in item:
            raise RuntimeError("Language key overrides must use name=key entries.")
        name, key = item.split("=", 1)
        name = name.strip().lower()
        key = key.strip().lower()
        if not name or not key:
            raise RuntimeError("Language key overrides must use non-empty name=key entries.")
        mapping[name] = key
    return mapping


def languages_for_api(languages: list[str], language_key_by_name: dict[str, str]) -> str | None:
    if not languages:
        return None
    return ",".join(language_key_by_name.get(language.lower(), language.lower()) for language in languages)


def canonical_language_filter(languages: list[str], language_key_by_name: dict[str, str]) -> set[str]:
    reverse = language_key_reverse(language_key_by_name)
    return {reverse.get(language.lower(), language.lower()) for language in languages}


def issue_language(issue: dict[str, Any], language_key_by_name: dict[str, str] | None = None) -> str:
    reverse = language_key_reverse(language_key_by_name or DEFAULT_LANGUAGE_KEYS)
    if issue.get("language"):
        raw_language = str(issue["language"]).lower()
        return reverse.get(raw_language, raw_language)
    rule = str(issue.get("rule", ""))
    if ":" in rule:
        raw_language = rule.split(":", 1)[0].lower()
        return reverse.get(raw_language, raw_language)
    component = str(issue.get("component", "")).lower()
    if component.endswith(".kt"):
        return "kotlin"
    if component.endswith(".groovy"):
        return "groovy"
    if component.endswith(".scala"):
        return "scala"
    if component.endswith(".java"):
        return "java"
    return "unknown"


def filter_issues(
    issues: list[dict[str, Any]],
    severities: list[str],
    languages: list[str],
    statuses: list[str],
    language_key_by_name: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    severity_set = {item.upper() for item in severities}
    language_key_by_name = language_key_by_name or DEFAULT_LANGUAGE_KEYS
    language_set = canonical_language_filter(languages, language_key_by_name)
    status_set = {item.upper() for item in statuses}
    result: list[dict[str, Any]] = []
    for issue in issues:
        language = issue_language(issue, language_key_by_name)
        if severity_set and str(issue.get("severity", "")).upper() not in severity_set:
            continue
        if language_set and language not in language_set:
            continue
        if status_set and str(issue.get("status", "")).upper() not in status_set:
            continue
        item = dict(issue)
        item["language"] = language
        result.append(item)
    return result


def render_markdown(issues: list[dict[str, Any]]) -> str:
    lines = ["# Sonar Issues", ""]
    lines.append(f"Total issues: {len(issues)}")
    lines.append("")
    severity_counts = Counter(str(issue.get("severity", "UNKNOWN")).upper() for issue in issues)
    language_counts = Counter(issue_language(issue) for issue in issues)
    lines.extend(["## Counts By Severity", ""])
    for key, value in sorted(severity_counts.items()):
        lines.append(f"- `{key}`: {value}")
    if not severity_counts:
        lines.append("- None")
    lines.extend(["", "## Counts By Language", ""])
    for key, value in sorted(language_counts.items()):
        lines.append(f"- `{key}`: {value}")
    if not language_counts:
        lines.append("- None")
    lines.extend(["", "## Issues", ""])
    for issue in issues:
        component = issue.get("component", "")
        line = issue.get("line", "")
        location = f"{component}:{line}" if line else str(component)
        lines.append(
            f"- `{issue.get('rule')}` [{issue_language(issue)}/{issue.get('severity')}]: "
            f"{issue.get('message', '')} ({location})"
        )
    if not issues:
        lines.append("- None")
    return "\n".join(lines) + "\n"


def pull_live_issues(args: argparse.Namespace, language_key_by_name: dict[str, str]) -> list[dict[str, Any]]:
    token_env = args.token_env
    token = os.environ.get(token_env or "")
    if not args.sonar_url or not token or not args.project_key:
        raise RuntimeError("Live issue pull requires --sonar-url, --token-env, and --project-key.")
    client = SonarApiClient(args.sonar_url, token)
    requested_languages = split_csv(args.languages)
    api_languages = languages_for_api(requested_languages, language_key_by_name)

    def fetch_page(page: int, page_size: int) -> dict[str, Any]:
        params = {
            "componentKeys": args.project_key,
            "severities": args.severities,
            "languages": api_languages,
            "statuses": args.statuses,
            "p": page,
            "ps": page_size,
        }
        return client.get_json("/api/issues/search", params)

    return fetch_paginated(fetch_page, "issues", args.page_size)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pull SonarQube issues")
    parser.add_argument("--sonar-url")
    parser.add_argument("--token-env")
    parser.add_argument("--project-key")
    parser.add_argument("--severities")
    parser.add_argument("--languages")
    parser.add_argument("--statuses")
    parser.add_argument("--language-key-overrides")
    parser.add_argument("--out", required=True)
    parser.add_argument("--markdown-out")
    parser.add_argument("--from-file")
    parser.add_argument("--page-size", type=int, default=500)
    args = parser.parse_args(argv)

    try:
        language_key_by_name = parse_language_key_overrides(args.language_key_overrides)
        if args.from_file:
            payload = read_json(args.from_file)
            issues = list(payload.get("issues", []))
        else:
            issues = pull_live_issues(args, language_key_by_name)
        filtered = filter_issues(
            issues,
            split_csv(args.severities),
            split_csv(args.languages),
            split_csv(args.statuses),
            language_key_by_name,
        )
        write_json(args.out, {"issues": filtered})
        if args.markdown_out:
            write_text(args.markdown_out, render_markdown(filtered))
        print(f"Wrote {len(filtered)} issue(s) to {args.out}")
        return 0
    except Exception as exc:
        token = os.environ.get(args.token_env or "")
        print(redact_text(str(exc), [token]), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
