# SONAR-REPAIR-05: Issue Helpers And Cleanup

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `scripts/sonar_export_rules.py`
- `scripts/sonar_pull_issues.py`
- `scripts/sonar_verify_no_new_issues.py`
- `tests/test_sonar_export_rules.py`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: low
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: TDD-helper-cleanup

## Exact Closure Slice

Fix helper-script gaps and small cleanup items identified in `review.md`.

The closed behavior is:

- Remove the unused `shutil` import from `scripts/sonar_export_rules.py`.
- `scripts/sonar_pull_issues.py` applies language-key overrides to live API language filters while keeping output languages canonical.
- Issue language inference respects configured key mappings.
- `scripts/sonar_verify_no_new_issues.py` defaults to `BLOCKER,CRITICAL,MAJOR`.
- New tests cover `--no-fallback`, no-new-issues failure path, and issue language key override behavior.

## Explicit Non-Closure

- Do not change importer formats.
- Do not change public default rule content.
- Do not change internal profile resolution.
- Do not change validation semantics.
- Do not modify docs outside memory.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-06-FINAL`

## Allowed Files

- `scripts/sonar_export_rules.py`
- `scripts/sonar_pull_issues.py`
- `scripts/sonar_verify_no_new_issues.py`
- `tests/test_sonar_export_rules.py`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-05/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-05-helpers.md`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_auto_mode_no_fallback_fails_without_internal_config -v`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_verify_no_new_issues_fails_for_new_major_by_default -v`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_pull_issues_live_mode_applies_language_key_overrides -v`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_verify_no_new_issues.py --baseline tests/fixtures/sonar/baseline_issues.json --latest tests/fixtures/sonar/latest_issues.json`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-05`

## Evidence Path

- `artifacts/SONAR-REPAIR-05/`
