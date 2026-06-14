# SONAR-REPAIR-11: Final Current Review

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `AGENTS.md`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-08/`
- `artifacts/SONAR-REPAIR-09/`
- `artifacts/SONAR-REPAIR-10/`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Produce a fresh final review note for the current implementation and document whether each `review.md` finding is resolved or conditionally accepted with evidence.

The closed behavior is:

- Current-state tests pass.
- Current generated rule validation passes from `/tmp` outputs.
- Evidence gates validate for the current repair tasks.
- `review.md` contains the required review sections and a current final conclusion.
- `MEMORY.md` records the current repair waves and evidence paths.

## Explicit Non-Closure

- Do not modify Python implementation behavior.
- Do not modify default rule pack contents.
- Do not modify generated `.ai-governance/sonar/rules/**`.
- Do not rewrite historical artifact logs.
- Do not commit changes.

## Remaining Follow-Up Task IDs

None

## Allowed Files

- `review.md`
- `MEMORY.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `artifacts/SONAR-REPAIR-11/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-11-final-current-review.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-repair-11-rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-repair-11-rules`
- `python3 scripts/sonar_pull_issues.py --from-file tests/fixtures/sonar/internal_issues_search.json --out /tmp/sonar-repair-11-issues.json --markdown-out /tmp/sonar-repair-11-issues.md --languages java,kotlin`
- `python3 scripts/sonar_verify_no_new_issues.py --baseline tests/fixtures/sonar/baseline_issues.json --latest tests/fixtures/sonar/latest_issues.json`
- `bash -n scripts/sonar_scan.sh`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-07`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-08`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-09`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-10`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-11`

## Evidence Path

- `artifacts/SONAR-REPAIR-11/`
