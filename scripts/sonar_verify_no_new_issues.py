#!/usr/bin/env python3
"""Verify that a latest Sonar issue snapshot adds no blocking issues."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any


def read_issues(path: str | Path) -> list[dict[str, Any]]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return list(payload.get("issues", []))


def split_csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [part.strip() for part in value.split(",") if part.strip()]


def issue_language(issue: dict[str, Any]) -> str:
    if issue.get("language"):
        return str(issue["language"]).lower()
    rule = str(issue.get("rule", ""))
    if ":" in rule:
        return rule.split(":", 1)[0].lower()
    return "unknown"


def issue_identity(issue: dict[str, Any]) -> tuple[Any, ...]:
    if issue.get("key"):
        return ("key", issue["key"])
    return (
        "shape",
        issue.get("rule"),
        issue.get("component"),
        issue.get("line"),
        issue.get("message"),
    )


def is_new_code_issue(issue: dict[str, Any]) -> bool:
    for key in ("isNew", "new", "newCode"):
        if key in issue:
            return bool(issue[key])
    return False


def new_matching_issues(
    baseline: list[dict[str, Any]],
    latest: list[dict[str, Any]],
    fail_on: list[str],
    languages: list[str],
    new_code_only: bool,
) -> list[dict[str, Any]]:
    baseline_ids = {issue_identity(issue) for issue in baseline}
    fail_set = {item.upper() for item in fail_on}
    language_set = {item.lower() for item in languages}
    result: list[dict[str, Any]] = []
    for issue in latest:
        if issue_identity(issue) in baseline_ids:
            continue
        if fail_set and str(issue.get("severity", "")).upper() not in fail_set:
            continue
        if language_set and issue_language(issue) not in language_set:
            continue
        if new_code_only and not is_new_code_issue(issue):
            continue
        result.append(issue)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify no new Sonar issues")
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--latest", required=True)
    parser.add_argument("--fail-on", default="BLOCKER,CRITICAL,MAJOR")
    parser.add_argument("--languages")
    parser.add_argument("--new-code-only", action="store_true")
    args = parser.parse_args(argv)

    baseline = read_issues(args.baseline)
    latest = read_issues(args.latest)
    failures = new_matching_issues(
        baseline,
        latest,
        split_csv(args.fail_on),
        split_csv(args.languages),
        args.new_code_only,
    )
    if failures:
        print(f"New matching Sonar issues found: {len(failures)}", file=sys.stderr)
        for issue in failures:
            print(
                f"- {issue.get('rule')} [{issue_language(issue)}/{issue.get('severity')}]: "
                f"{issue.get('component')}:{issue.get('line', '')}",
                file=sys.stderr,
            )
        return 1
    print("No new matching issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
