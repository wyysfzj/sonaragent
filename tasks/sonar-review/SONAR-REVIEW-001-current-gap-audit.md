# SONAR-REVIEW-001: Current Sonar Gap Audit

## Design References

- `AGENTS.md`
- `MEMORY.md`
- `SonarSkillgoal.md`
- `review.md`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`
- `artifacts/SONAR-REPAIR-00/`
- `artifacts/SONAR-REPAIR-01/`
- `artifacts/SONAR-REPAIR-02/`
- `artifacts/SONAR-REPAIR-03/`
- `artifacts/SONAR-REPAIR-04/`
- `artifacts/SONAR-REPAIR-05/`
- `artifacts/SONAR-REPAIR-06/`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Review the current implementation against `SonarSkillgoal.md` and write the full objective audit into `review.md`.

The closed behavior is:

- Review uses Superpowers-style two-stage structure: Spec Compliance first, Code Quality second.
- Review includes `grill-me` decision questioning and `diagnose` feedback loops.
- Review audits `artifacts/<TASK-ID>/` evidence completeness and atomicity.
- Findings are ranked by Critical, Major, and Minor severity with concrete file or artifact locations.
- `review.md` contains GAP summary, Spec Compliance, deep findings, evidence audit, issue list, repair suggestions, and final PASS or CONDITIONAL PASS or FAIL conclusion.

## Explicit Non-Closure

- Do not repair implementation code.
- Do not modify tests or fixtures.
- Do not modify rule packs.
- Do not modify Sonar governance docs outside `review.md`.
- Do not change prior repair artifacts except this review task evidence.

## Remaining Follow-Up Task IDs

None

## Allowed Files

- `tasks/sonar-review/SONAR-REVIEW-001-current-gap-audit.md`
- `review.md`
- `MEMORY.md`
- `artifacts/SONAR-REVIEW-001/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-review/SONAR-REVIEW-001-current-gap-audit.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-01`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-02`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-03`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-04`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-05`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-06`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REVIEW-001`

## Evidence Path

- `artifacts/SONAR-REVIEW-001/`
