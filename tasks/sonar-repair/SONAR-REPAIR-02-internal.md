# SONAR-REPAIR-02: Internal Precedence And Language Detection

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: TDD-single-script-core

## Exact Closure Slice

Fix internal SonarQube rule-source precedence and internal language-key detection in `scripts/sonar_export_rules.py`.

The closed behavior is:

- With both `project_key` and explicit `profile_keys`, project quality profiles are queried first and project profile rules are used when found.
- Explicit profile keys are used when no project profile can be resolved or no project key is configured.
- Rule-source precedence is `Internal project active rules > internal explicit profile rules > public default rules`.
- When an internal API exposes available languages, detected internal keys are used for requested JVM languages.
- Explicit `language_key_overrides` remain highest priority over detected keys.
- New tests cover project profile precedence, explicit-profile fallback, detected language keys, and override priority.

## Explicit Non-Closure

- Do not modify snapshot importer formats.
- Do not modify public default rule pack contents.
- Do not harden `validate`.
- Do not modify issue helper scripts.
- Do not change documentation outside memory.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-03-SNAPSHOT`
- `SONAR-REPAIR-04-VALIDATE`
- `SONAR-REPAIR-05-HELPERS`
- `SONAR-REPAIR-06-FINAL`

## Allowed Files

- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `tests/fixtures/sonar/internal_languages.json`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-02/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-02-internal.md`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_project_profile_precedence_wins_over_explicit_profiles -v`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_explicit_profiles_used_when_project_profiles_missing -v`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_internal_language_keys_are_detected_from_api -v`
- `python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_language_key_overrides_beat_detected_keys -v`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-02`

## Evidence Path

- `artifacts/SONAR-REPAIR-02/`
