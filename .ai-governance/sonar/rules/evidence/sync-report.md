# Sonar Rules Sync Report

- Source type: `public-default`
- Sync mode: `public`
- Languages requested: `java, kotlin, groovy, scala`
- Languages resolved: `groovy, java, kotlin, scala`
- Profile keys used: `None`
- Fallback used: `False`
- Fallback reason: None
- Timestamp: `2026-06-14T10:04:03Z`

## Rule Counts By Language

- `groovy`: 62
- `java`: 763
- `kotlin`: 175
- `scala`: 41

## Rule Counts By Severity

- `BLOCKER`: 75
- `CRITICAL`: 196
- `INFO`: 19
- `MAJOR`: 491
- `MINOR`: 260

## Warnings

- None

## Commands Run

- `python scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir .ai-governance/sonar/rules --default-rules-dir .ai-governance/sonar/default-rules`
