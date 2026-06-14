# SONAR-REPAIR-01: Repair SONAR-GOV-001 Evidence Patch

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `tasks/SONAR-GOV-001.md`
- `artifacts/SONAR-GOV-001/`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: evidence-repair-only

## Exact Closure Slice

Repair the prior `SONAR-GOV-001` evidence bundle so its patch is non-empty and reviewable despite the repository having no baseline commit.

The closed behavior is:

- `artifacts/SONAR-GOV-001/git/diff.patch` contains a readable add-file patch for files delivered by `SONAR-GOV-001`.
- The repaired patch includes implementation, documentation, test, task, and evidence-report files that were invisible to the original `git diff`.
- The repair summary records the diagnosis: untracked files were not captured by the original patch command.
- `SONAR-GOV-001` evidence gate still validates.
- `SONAR-REPAIR-01` evidence records the repair.

## Explicit Non-Closure

- Do not modify source scripts.
- Do not modify tests.
- Do not modify rule packs.
- Do not modify Sonar docs.
- Do not change `tasks/SONAR-GOV-001.md`.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-02-INTERNAL`
- `SONAR-REPAIR-03-SNAPSHOT`
- `SONAR-REPAIR-04-VALIDATE`
- `SONAR-REPAIR-05-HELPERS`
- `SONAR-REPAIR-06-FINAL`

## Allowed Files

- `artifacts/SONAR-GOV-001/git/diff.patch`
- `artifacts/SONAR-GOV-001/summary.md`
- `artifacts/SONAR-GOV-001/outputs/**`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-01/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-01-evidence.md`
- `test -s artifacts/SONAR-GOV-001/git/diff.patch`
- `grep -q "scripts/sonar_export_rules.py" artifacts/SONAR-GOV-001/git/diff.patch`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-GOV-001`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-01`

## Evidence Path

- `artifacts/SONAR-REPAIR-01/`
