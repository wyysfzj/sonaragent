# SONAR-PACK-13: Public Rule Source Discovery

## Design References

- `SonarSkillgoal.md`
- `review.md`
- `.ai-governance/sonar/default-rules/metadata.json`
- `docs/superpowers/plans/2026-06-14-sonar-public-pack-upgrade.md`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-prereq-heavy-story

## Exact Closure Slice

Identify a traceable public machine-readable source for JVM Sonar rules and record the source decision.

The closed behavior is:

- Public source probes are recorded in command logs.
- The selected source covers Java, Kotlin, Groovy, and Scala or the task is marked BLOCKED.
- `.ai-governance/sonar/evidence/public-rules-source-decision.md` records candidate sources, selected source, retrieval approach, language keys, expected format, and blocker status.

## Explicit Non-Closure

- Do not modify importer behavior.
- Do not modify default rule pack files.
- Do not update docs beyond the source decision evidence.
- Do not update `review.md`.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-PACK-14-IMPORTER-COMPATIBILITY`
- `SONAR-PACK-15-PUBLIC-PACK-GENERATION`
- `SONAR-PACK-16-VALIDATION-DOCS`
- `SONAR-PACK-17-FINAL-REVIEW`

## Allowed Files

- `.ai-governance/sonar/evidence/public-rules-source-decision.md`
- `MEMORY.md`
- `artifacts/SONAR-PACK-13/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-13-source-discovery.md`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-13`

## Evidence Path

- `artifacts/SONAR-PACK-13/`
