# SONAR-REPAIR-03: Snapshot Importer And Public Rule Pack

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `scripts/sonar_export_rules.py`
- `.ai-governance/sonar/default-rules/`
- `tests/fixtures/sonar/`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: TDD-data-importer

## Exact Closure Slice

Make `import-public-snapshot` accept JSON, XML, and CSV snapshots using Python stdlib, and remove the demo-only public pack gap without inventing public rule content.

The closed behavior is:

- JSON snapshot import still works.
- XML snapshot import works through `xml.etree.ElementTree`.
- CSV snapshot import works through `csv.DictReader`.
- All import paths normalize into the existing rule schema.
- Public default metadata records traceable provenance, snapshot format, language coverage, rule count, counts by language, and counts by severity.
- The committed public pack is either replaced by a traceable public JVM snapshot or explicitly generated from a documented prepared snapshot source.
- New tests cover JSON, XML, and CSV import.

## Explicit Non-Closure

- Do not change internal profile precedence.
- Do not change internal language-key detection.
- Do not harden `validate`.
- Do not modify issue helper scripts.
- Do not create private or internal rule content.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-04-VALIDATE`
- `SONAR-REPAIR-05-HELPERS`
- `SONAR-REPAIR-06-FINAL`

## Allowed Files

- `scripts/sonar_export_rules.py`
- `.ai-governance/sonar/default-rules/metadata.json`
- `.ai-governance/sonar/default-rules/public-jvm-rules.raw.json`
- `.ai-governance/sonar/default-rules/public-jvm-rules.normalized.json`
- `.ai-governance/sonar/default-rules/public-jvm-rules.summary.md`
- `tests/test_sonar_export_rules.py`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.json`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.xml`
- `tests/fixtures/sonar/public_jvm_rules_snapshot.csv`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-03/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-03-snapshot.md`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_import_public_snapshot_accepts_json_xml_and_csv -v`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.json --out-dir /tmp/sonar-public-import-json`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.xml --out-dir /tmp/sonar-public-import-xml`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.csv --out-dir /tmp/sonar-public-import-csv`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-03`

## Evidence Path

- `artifacts/SONAR-REPAIR-03/`
