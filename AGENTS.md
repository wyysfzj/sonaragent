# Agent Instructions

## Core Iron Laws

These rules are mandatory for every agent working in this repository:

1. Always apply Karpathy Guidelines.
   - Think before changing files: state assumptions, surface ambiguity, and choose the simplest workable approach.
   - Make surgical changes only. Every changed line must trace to the user's request or a verified prerequisite.
   - Avoid speculative abstractions, broad rewrites, and unrelated cleanup.
   - Define success criteria and verify them before claiming completion.

2. Always apply Superpowers.
   - Check for relevant skills before acting, including before clarifying questions.
   - If a skill applies, read and follow its current instructions.
   - Use the Superpowers workflow for brainstorming, planning, TDD, debugging, verification, review, and other matching work.
   - Do not bypass a required skill because a task looks small.

3. Always apply Atomic Evidence Gates for implementation work.
   - Keep work constrained to one explicit atomic task or a declared planning-only scope.
   - Establish the closure slice before edits: behavior, non-closure boundaries, allowed files, verification commands, and follow-up IDs.
   - Produce and validate evidence artifacts when executing an atomic task with a task file.
   - Do not claim PASS until verification has run, evidence exists where required, and scope compliance has been checked.

If these laws conflict with each other, follow the stricter workflow. If they conflict with direct user instructions, system/developer instructions, or safety constraints, surface the conflict before proceeding.

## Superpowers Execution Loop

Every non-trivial task must start from the Superpowers loop before implementation:

1. Skill check: read and apply every relevant Superpowers, Karpathy, mattpocock, and Atomic Evidence skill before acting.
2. Brainstorming: clarify intent, constraints, success criteria, risks, and alternatives before design or behavior changes.
3. Planning: write a concrete plan before implementation. For large work, split the plan into waves.
4. Atomic tasking: create one clear atomic task file before coding execution, preferably under `tasks/<area>/<TASK-ID>.md` or `tasks/<TASK-ID>.md`.
5. Execution and verification: execute only the current atomic task, verify with evidence, then update memory.

Large tasks must be decomposed into waves before coding starts. Each wave must have explicit closure, non-closure, allowed files, verification commands, evidence path, and dependency ordering. Shared files require serialized ownership across waves.

## Atomic Task Default

Coding tasks are strictly atomic by default:

- A coding task starts only from one exact task file path or a batch manifest that maps one task file path to one execution agent.
- Each atomic task must define Exact Closure Slice, Explicit Non-Closure, Remaining Follow-Up Task IDs, Allowed Files, Verification Commands, and Evidence Path.
- YAGNI is mandatory: do not implement behavior outside the active atomic task.
- Surgical changes are mandatory: every changed line must trace to the active task or a verified prerequisite.
- The only allowed bypass is an explicit prompt-level instruction for clearly trivial work. Even then, record the bypass reason in the final response or evidence.

## TDD And Evidence

All coding changes must follow strict TDD RED-GREEN-REFACTOR:

1. RED: write or identify a failing test for the intended behavior.
2. GREEN: make the smallest implementation that passes.
3. REFACTOR: clean only after tests pass, without changing behavior.

All coding tasks and substantial executable work must run through Atomic Evidence Gates:

- Initialize evidence before edits.
- Run required checks through the evidence wrapper.
- Finalize and validate evidence before claiming PASS.
- Evidence must include `artifacts/<TASK-ID>/results.jsonl`, `summary.md`, `git/diff.patch`, command logs, and dirty-baseline files when the task starts dirty.
- If untracked files are part of the task, ensure the evidence captures their contents or a reviewable patch, not only `git status`.

## mattpocock Precision Tools

Use mattpocock skills as the precision toolbox:

- Use `grill-me` style questioning for important plans, architecture choices, workflow changes, and ambiguous requirements. Resolve decision branches before coding.
- Use `diagnose` for bugs, regressions, failing checks, evidence gaps, and suspicious behavior. Build a deterministic feedback loop before fixing.
- Use review-oriented workflows for major changes and report findings by severity with file and line references.

## Memory Discipline

`MEMORY.md` is the repository memory for agent process decisions.

Update `MEMORY.md` after every major task, wave, session-ending decision, architecture change, workflow change, or evidence-significant event. Each update must include:

- date
- decision or change
- reason
- affected files or scope
- evidence path
- follow-up tasks or `None`

## Project State

This repository contains a local Sonar JVM rules governance package for AI-assisted coding. It uses Python 3.11 standard-library scripts, Markdown skills/agents, JSON rule packs, and `unittest` tests.

## Working Guidelines

- Do not assume a language, framework, package manager, or test runner until project files establish one.
- Prefer `rg` or `rg --files` for searching once files exist.
- Keep new files scoped to the user's explicit request.
- Preserve user changes in the working tree; do not reset, clean, or overwrite unrelated work.
- Before JVM code generation or remediation, use `.skills/sonar-quality-guard/SKILL.md` and the local distilled Sonar rules.
- Never commit real Sonar tokens, internal URLs, project keys, or private rule content unless repository policy explicitly allows the internal rule pack.
- For process-sensitive work, update `MEMORY.md` before ending the session.

## Verification

- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir .ai-governance/sonar/rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules`
- `python3 scripts/sonar_export_rules.py summarize --rules-dir .ai-governance/sonar/rules`
- `python3 scripts/sonar_pull_issues.py --from-file tests/fixtures/sonar/internal_issues_search.json --out /tmp/sonar-issues.json --markdown-out /tmp/sonar-issues.md --languages java,kotlin`
- `python3 scripts/sonar_verify_no_new_issues.py --baseline tests/fixtures/sonar/baseline_issues.json --latest tests/fixtures/sonar/latest_issues.json --fail-on BLOCKER,CRITICAL,MAJOR`
- `bash -n scripts/sonar_scan.sh`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate <TASK-ID>`
