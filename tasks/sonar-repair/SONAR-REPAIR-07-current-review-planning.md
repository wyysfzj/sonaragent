# SONAR-REPAIR-07: Current Review Repair Planning

## Design References

- `AGENTS.md`
- `MEMORY.md`
- `review.md`
- `SonarSkillgoal.md`
- `docs/superpowers/plans/2026-06-14-sonar-current-review-repair.md`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Create the current-review repair plan and atomic task files for the remaining `review.md` findings.

The closed behavior is:

- The plan records Brainstorming, grill-me decisions, diagnose loops, wave decomposition, dependency order, and stop conditions.
- Each follow-up task file has exact closure, explicit non-closure, remaining follow-up IDs, allowed files, verification commands, and evidence path.
- No implementation code changes are made in this task.

## Explicit Non-Closure

- Do not modify Python implementation files.
- Do not modify generated Sonar rule packs.
- Do not update `review.md` conclusions.
- Do not rewrite historical artifact logs.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-08-FINAL-EVIDENCE-ATOMICITY`
- `SONAR-REPAIR-09-LANGUAGE-WARNING-DOCS`
- `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`
- `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## Allowed Files

- `docs/superpowers/plans/2026-06-14-sonar-current-review-repair.md`
- `tasks/sonar-repair/SONAR-REPAIR-07-current-review-planning.md`
- `tasks/sonar-repair/SONAR-REPAIR-08-final-evidence-atomicity.md`
- `tasks/sonar-repair/SONAR-REPAIR-09-language-warning-docs.md`
- `tasks/sonar-repair/SONAR-REPAIR-10-public-pack-acceptance.md`
- `tasks/sonar-repair/SONAR-REPAIR-11-final-current-review.md`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-07/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-07-current-review-planning.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-08-final-evidence-atomicity.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-09-language-warning-docs.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-10-public-pack-acceptance.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-11-final-current-review.md`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-07`

## Evidence Path

- `artifacts/SONAR-REPAIR-07/`
