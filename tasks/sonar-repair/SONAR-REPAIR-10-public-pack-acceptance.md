# SONAR-REPAIR-10: Public Pack Acceptance Evidence

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `.ai-governance/sonar/default-rules/metadata.json`
- `.ai-governance/sonar/evidence/implementation-report.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `docs/sonar-agent-governance.md`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Record a concrete acceptance decision for the public default pack finding without inventing public rule content.

The closed behavior is:

- The implementation evidence explicitly says the committed public pack is an offline fallback seed.
- The evidence ties production public coverage to the prepared snapshot importer allowed by `SonarSkillgoal.md`.
- The evidence names JSON, XML, and CSV as supported prepared snapshot formats.
- The evidence does not claim the seed is a full public Sonar JVM corpus.

## Explicit Non-Closure

- Do not invent or hand-author additional public Sonar rule content.
- Do not modify importer behavior.
- Do not modify internal Sonar behavior.
- Do not modify generated `.ai-governance/sonar/rules/**`.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## Allowed Files

- `.ai-governance/sonar/evidence/implementation-report.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `docs/sonar-agent-governance.md`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-10/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-10-public-pack-acceptance.md`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.json --out-dir /tmp/sonar-repair-10-default-json`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.xml --out-dir /tmp/sonar-repair-10-default-xml`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.csv --out-dir /tmp/sonar-repair-10-default-csv`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_import_public_snapshot_accepts_json_xml_and_csv -v`
- `rg -n "offline fallback seed|prepared snapshot importer|full public Sonar JVM corpus|JSON, XML, and CSV" .ai-governance/sonar/evidence docs/sonar-agent-governance.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-10`

## Evidence Path

- `artifacts/SONAR-REPAIR-10/`
