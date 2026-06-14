# SONAR-PACK-12: Public Pack Upgrade Planning

## Design References

- `AGENTS.md`
- `MEMORY.md`
- `SonarSkillgoal.md`
- `review.md`
- `docs/superpowers/plans/2026-06-14-sonar-public-pack-upgrade.md`

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-prereq-heavy-story

## Exact Closure Slice

Create the public-pack upgrade plan and atomic task files required to upgrade the committed public JVM default pack.

The closed behavior is:

- The plan records Brainstorming, grill-me decisions, diagnose loops, wave decomposition, dependency order, and stop conditions.
- Follow-up task files define exact closure, explicit non-closure, remaining follow-up IDs, allowed files, verification commands, and evidence path.
- No source acquisition, importer change, rule-pack generation, or final review update is performed in this task.

## Explicit Non-Closure

- Do not fetch public rule data.
- Do not modify Python implementation behavior.
- Do not modify `.ai-governance/sonar/default-rules/**`.
- Do not update `review.md` conclusions.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-PACK-13-SOURCE-DISCOVERY`
- `SONAR-PACK-14-IMPORTER-COMPATIBILITY`
- `SONAR-PACK-15-PUBLIC-PACK-GENERATION`
- `SONAR-PACK-16-VALIDATION-DOCS`
- `SONAR-PACK-17-FINAL-REVIEW`

## Allowed Files

- `docs/superpowers/plans/2026-06-14-sonar-public-pack-upgrade.md`
- `tasks/sonar-public-pack/SONAR-PACK-12-planning.md`
- `tasks/sonar-public-pack/SONAR-PACK-13-source-discovery.md`
- `tasks/sonar-public-pack/SONAR-PACK-14-importer-compatibility.md`
- `tasks/sonar-public-pack/SONAR-PACK-15-public-pack-generation.md`
- `tasks/sonar-public-pack/SONAR-PACK-16-validation-docs.md`
- `tasks/sonar-public-pack/SONAR-PACK-17-final-review.md`
- `MEMORY.md`
- `artifacts/SONAR-PACK-12/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-12-planning.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-13-source-discovery.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-14-importer-compatibility.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-15-public-pack-generation.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-16-validation-docs.md`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-17-final-review.md`
- `python3 -m unittest discover -s tests -v`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-12`

## Evidence Path

- `artifacts/SONAR-PACK-12/`
