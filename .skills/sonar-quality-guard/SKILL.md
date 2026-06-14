---
name: sonar-quality-guard
description: Use before generating, modifying, reviewing, or remediating JVM code when local Sonar rules are available.
---

# Sonar Quality Guard

## Purpose

Use local Sonar rule knowledge to prevent new JVM issues during vibe coding and to guide safe remediation of existing issues.

## When To Use

Use this skill before generating, modifying, reviewing, or remediating Java, Kotlin, Groovy, or Scala code.

## Source Of Truth

1. Internal project active rules in `.ai-governance/sonar/rules/normalized/active-rules.json`.
2. Internal explicit profile rules in the same normalized file when profile keys were used.
3. Public default rules in `.ai-governance/sonar/default-rules/`.

Never assume public rules are the source of truth when internal project or profile rules are available.

## Public Versus Internal Precedence

Follow this precedence:

```text
Internal project active rules > internal explicit profile rules > public default rules
```

If internal rules are unavailable, use the committed public default pack and record the fallback reason.

## JVM Language Scope

Supported canonical language names:

- `java`
- `kotlin`
- `groovy`
- `scala`

Language keys may be overridden by `.ai-governance/sonar/config.json` because SonarQube plugins can expose different identifiers.

## Mandatory Workflow

1. Identify the target language before coding.
2. Load only rules relevant to that language.
3. Prefer internal rules when `.ai-governance/sonar/rules/` exists.
4. Fall back to public default rules only when internal rules are missing or unavailable.
5. Make the smallest semantic-preserving change.
6. Avoid `NOSONAR` unless the user explicitly approves it.
7. Recommend or run verification commands after code generation.

## Pre-Generation Checklist

- Target language identified.
- Target files identified.
- Applicable local rule source selected.
- High-risk rules reviewed from `distilled/high-risk-rules.md`.
- Existing tests or build commands identified.

## Post-Generation Checklist

- Patch is small and scoped.
- No broad refactor was introduced.
- No internal rule content was shared outside the repository.
- Verification command was run or reported exactly.
- Any unresolved Sonar risk is documented.

## Rules For Scanning Existing Code

- Establish a baseline with build, tests, and current Sonar issues when available.
- Pull issues with `scripts/sonar_pull_issues.py` when internal SonarQube is configured.
- Group issues by language, severity, rule key, file, and fix risk.
- Work one rule group or one small file group per iteration.

## Rules For Safe Remediation

- Read the exact rule summary before editing.
- Preserve behavior; add tests before changing risky logic.
- Prefer local changes over broad abstractions.
- Stop if build, tests, or behavior regress.
- Separate safe automatic fixes, risky fixes requiring review, likely false positives, and design-level refactors.

## Anti-Patterns

- Using `NOSONAR` to hide issues by default.
- Applying public fallback rules while ignoring available internal rules.
- Refactoring unrelated code during remediation.
- Fixing several rule groups in one patch.
- Breaking business behavior to satisfy rule text.
- Printing or committing Sonar tokens.

## Completion Criteria

- Relevant language rules were read.
- Internal/public precedence was respected.
- The patch is minimal and behavior-preserving.
- Verification commands were run or explicitly requested.
- Remaining risks and false-positive candidates are documented.
