# SONAR-PACK-14: Importer Compatibility

## Design References

- `.ai-governance/sonar/evidence/public-rules-source-decision.md`
- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.*`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Prove the selected public rule snapshot can be imported through the current importer, or make the smallest tested compatibility change required by the selected source format.

The closed behavior is:

- Existing JSON/XML/CSV importer tests continue to pass.
- A selected-source compatibility fixture or `/tmp` snapshot import proves the real source format can produce normalized rules.
- If importer code changes are required, a RED test fails before the change and passes after the change.

## Explicit Non-Closure

- Do not generate or commit the final default pack.
- Do not change internal SonarQube precedence or token handling.
- Do not update docs or `review.md`.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-PACK-15-PUBLIC-PACK-GENERATION`
- `SONAR-PACK-16-VALIDATION-DOCS`
- `SONAR-PACK-17-FINAL-REVIEW`

## Allowed Files

- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.json`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.xml`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.csv`
- `MEMORY.md`
- `artifacts/SONAR-PACK-14/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-14-importer-compatibility.md`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_import_public_snapshot_accepts_json_xml_and_csv -v`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-14`

## Evidence Path

- `artifacts/SONAR-PACK-14/`
