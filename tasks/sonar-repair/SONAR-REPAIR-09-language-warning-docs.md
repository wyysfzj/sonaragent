# SONAR-REPAIR-09: Language Warning And Guide Docs

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `docs/vscode-copilot-sonar-guide.md`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: low
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Add observability for failed internal language-key detection and align the VS Code guide with implemented importer formats.

The closed behavior is:

- A RED test proves `/api/languages/list` failure produces a sync warning.
- `resolve_internal_language_keys()` returns a warning when language-list detection fails.
- Internal export writes that warning to `sync-report.json` and `sync-report.md`.
- `docs/vscode-copilot-sonar-guide.md` shows JSON, XML, and CSV prepared snapshot import commands.

## Explicit Non-Closure

- Do not change internal precedence behavior.
- Do not change importer parsing behavior.
- Do not modify default rule pack contents.
- Do not modify final review conclusions.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`
- `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## Allowed Files

- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `docs/vscode-copilot-sonar-guide.md`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-09/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-09-language-warning-docs.md`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_internal_language_detection_failure_is_reported -v`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-repair-09-rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-repair-09-rules`
- `rg -n "public-sonar-jvm-rules\\.(json|xml|csv)" docs/vscode-copilot-sonar-guide.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-09`

## Evidence Path

- `artifacts/SONAR-REPAIR-09/`
