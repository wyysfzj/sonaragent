# SONAR-PACK-15: Public Default Pack Generation

## Design References

- `.ai-governance/sonar/evidence/public-rules-source-decision.md`
- `.ai-governance/sonar/default-rules/metadata.json`
- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-prereq-heavy-story

## Exact Closure Slice

Generate and commit the upgraded public JVM default pack from the selected traceable source.

The closed behavior is:

- `.ai-governance/sonar/default-rules/metadata.json` records source reference, retrieval/import timestamp, snapshot format, rule count, counts by language, counts by severity, provenance notes, and a committed-pack statement.
- `.ai-governance/sonar/default-rules/public-jvm-rules.raw.json` contains traceable raw snapshot data.
- `.ai-governance/sonar/default-rules/public-jvm-rules.normalized.json` conforms to the normalized schema.
- `.ai-governance/sonar/default-rules/public-jvm-rules.summary.md` summarizes the committed pack.
- Tests prove all four JVM languages are present, metadata no longer uses `offline_fallback_seed`, and rule count is materially greater than 4.

## Explicit Non-Closure

- Do not modify internal SonarQube behavior.
- Do not write generated active rules under `.ai-governance/sonar/rules/**`.
- Do not update docs beyond directly needed test fixtures or pack files.
- Do not update `review.md`.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-PACK-16-VALIDATION-DOCS`
- `SONAR-PACK-17-FINAL-REVIEW`

## Allowed Files

- `.ai-governance/sonar/default-rules/metadata.json`
- `.ai-governance/sonar/default-rules/public-jvm-rules.raw.json`
- `.ai-governance/sonar/default-rules/public-jvm-rules.normalized.json`
- `.ai-governance/sonar/default-rules/public-jvm-rules.summary.md`
- `tests/test_sonar_export_rules.py`
- `MEMORY.md`
- `artifacts/SONAR-PACK-15/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-15-public-pack-generation.md`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_committed_public_default_pack_is_upgraded_and_traceable -v`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-pack-15-rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-pack-15-rules`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-15`

## Evidence Path

- `artifacts/SONAR-PACK-15/`
