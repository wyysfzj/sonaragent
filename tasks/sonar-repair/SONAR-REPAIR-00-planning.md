# SONAR-REPAIR-00: Review Repair Planning And Wave Breakdown

## Design References

- `AGENTS.md`
- `MEMORY.md`
- `review.md`
- `SonarSkillgoal.md`
- `/Users/cfcc/.codex/superpowers/skills/brainstorming/SKILL.md`
- `/Users/cfcc/.codex/superpowers/skills/writing-plans/SKILL.md`
- `/Users/cfcc/.codex/superpowers/skills/test-driven-development/SKILL.md`
- `/Users/cfcc/.codex/skills/atomic-evidence-gates/SKILL.md`
- `/Users/cfcc/.codex/skills/grill-me/SKILL.md`
- `/Users/cfcc/.codex/skills/diagnose/SKILL.md`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: multi-wave-serialized-repair

## Exact Closure Slice

Create a repair plan and serialized atomic wave task files for every finding in `review.md` that blocks or weakens compliance with `SonarSkillgoal.md`.

The closed behavior is:

- The repair plan maps each review finding to one repair wave.
- Every wave has a task file under `tasks/sonar-repair/`.
- Every wave task defines exact closure, explicit non-closure, remaining follow-up IDs, allowed files, verification commands, and evidence path.
- The plan records key `grill-me` decision questions and `diagnose` feedback loops before coding.
- `MEMORY.md` records the planning decision and evidence path.

## Explicit Non-Closure

- Do not modify Sonar implementation scripts.
- Do not modify tests.
- Do not modify local rule packs.
- Do not repair `SONAR-GOV-001` evidence yet.
- Do not run source behavior changes.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-01-EVIDENCE`
- `SONAR-REPAIR-02-INTERNAL`
- `SONAR-REPAIR-03-SNAPSHOT`
- `SONAR-REPAIR-04-VALIDATE`
- `SONAR-REPAIR-05-HELPERS`
- `SONAR-REPAIR-06-FINAL`

## Allowed Files

- `tasks/sonar-repair/SONAR-REPAIR-00-planning.md`
- `tasks/sonar-repair/SONAR-REPAIR-01-evidence.md`
- `tasks/sonar-repair/SONAR-REPAIR-02-internal.md`
- `tasks/sonar-repair/SONAR-REPAIR-03-snapshot.md`
- `tasks/sonar-repair/SONAR-REPAIR-04-validate.md`
- `tasks/sonar-repair/SONAR-REPAIR-05-helpers.md`
- `tasks/sonar-repair/SONAR-REPAIR-06-final.md`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-00/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-00-planning.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-01-evidence.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-02-internal.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-03-snapshot.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-04-validate.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-05-helpers.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-06-final.md`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-00`

## Evidence Path

- `artifacts/SONAR-REPAIR-00/`
