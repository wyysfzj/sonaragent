# PROCESS-GOV-001: Global Agent Workflow Governance

## Design References

- `AGENTS.md`
- User request on global process enforcement
- `/Users/cfcc/.codex/superpowers/skills/brainstorming/SKILL.md`
- `/Users/cfcc/.codex/skills/atomic-evidence-gates/SKILL.md`
- `/Users/cfcc/.codex/skills/karpathy-guidelines/SKILL.md`
- `/Users/cfcc/.codex/skills/grill-me/SKILL.md`
- `/Users/cfcc/.codex/skills/diagnose/SKILL.md`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: low
- be_fe_coupling: none
- evidence_cost: low
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Install repository-level process governance so future agent work defaults to:

- Superpowers skill check before action.
- Brainstorming before design or behavior changes.
- Planning before implementation.
- Atomic task files under `tasks/` before coding execution.
- Wave decomposition when the requested work is too large for one atomic task.
- Strict atomic execution by default, with explicit prompt-authorized bypass only for clearly trivial tasks.
- TDD RED-GREEN-REFACTOR for coding tasks.
- Atomic Evidence Gates for coding tasks and substantial executable work.
- YAGNI and surgical changes for every task.
- Complete audit evidence under `artifacts/<TASK-ID>/`.
- `MEMORY.md` updates after major tasks or session-ending decisions.

## Explicit Non-Closure

- Do not change Sonar governance implementation behavior.
- Do not modify tests or source scripts.
- Do not repair prior `SONAR-GOV-001` review findings.
- Do not commit changes.

## Remaining Follow-Up Task IDs

None

## Allowed Files

- `AGENTS.md`
- `MEMORY.md`
- `tasks/PROCESS-GOV-001.md`
- `artifacts/PROCESS-GOV-001/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/PROCESS-GOV-001.md`
- `python3 - <<'PY'
from pathlib import Path
agents = Path("AGENTS.md").read_text(encoding="utf-8")
memory = Path("MEMORY.md").read_text(encoding="utf-8")
required_agents = [
    "Superpowers Execution Loop",
    "Brainstorming",
    "Planning",
    "Atomic Task",
    "RED-GREEN-REFACTOR",
    "MEMORY.md",
]
required_memory = [
    "Global Agent Workflow Governance",
    "Brainstorming",
    "Atomic Evidence Gates",
    "RED-GREEN-REFACTOR",
]
missing = [item for item in required_agents if item not in agents]
missing += [item for item in required_memory if item not in memory]
if missing:
    raise SystemExit("Missing governance markers: " + ", ".join(missing))
print("Process governance markers PASS")
PY`

## Evidence Path

- `artifacts/PROCESS-GOV-001/`
