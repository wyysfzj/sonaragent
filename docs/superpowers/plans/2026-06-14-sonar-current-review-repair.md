# Sonar Current Review Repair Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Resolve the current `review.md` FAIL findings against `SonarSkillgoal.md` without broadening the Sonar governance package.

**Architecture:** Keep the existing stdlib-only Python scripts and generated rule-pack layout. Repair the remaining gaps through serialized atomic tasks: evidence atomicity, warning/docs cleanup, public-pack acceptance evidence, and final review evidence.

**Tech Stack:** Python 3.11 stdlib, Markdown governance docs, JSON rule packs, `unittest`, Atomic Evidence Gates.

---

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-single-lane-story

## Brainstorming Result

The current `review.md` shows that primary script behavior is already mostly repaired. The remaining work must stay narrow:

- prove final verification without writing repo generated files outside the active task allowlist;
- add a sync warning when internal language-key detection fails;
- document XML and CSV importer usage in the VS Code guide;
- re-review the public pack finding against the `SonarSkillgoal.md` importer exception and available source evidence;
- produce a fresh final review note with current evidence.

The public pack decision branch is fixed for this repair: do not invent public Sonar rule content. The committed seed remains acceptable only when the final review explicitly ties acceptance to the documented prepared-snapshot importer path.

## Grill-Me Decision Questions

1. Should final integration verification write `.ai-governance/sonar/rules/**`?
   - Answer: No. Verification-only export and summarize commands must write to `/tmp` unless the active task allowlist includes generated rule files.

2. Should the language-list API failure be silent?
   - Answer: No. The sync report should record that detection failed and defaults or explicit overrides were used.

3. Should the public pack be expanded with invented rule summaries?
   - Answer: No. Public rule content must be traceable, or acceptance must be through the prepared-snapshot importer route in `SonarSkillgoal.md`.

4. Should old `SONAR-REPAIR-06` evidence be rewritten?
   - Answer: No. Create superseding evidence that is atomic and references the old problem clearly.

## Diagnose Feedback Loops

- Evidence atomicity loop: run final verification using `/tmp` outputs, then validate the new task gate and confirm no repo generated files are newly touched by the task.
- Language warning loop: add a failing test where `/api/languages/list` raises, then make the sync report warnings include the detection failure.
- Docs loop: check the VS Code guide includes JSON, XML, and CSV importer examples.
- Public pack loop: verify default metadata still marks the seed clearly and final review explains the importer-path acceptance without claiming a full corpus.

## Wave Decomposition

### Wave 7: Current Review Planning

Task: `tasks/sonar-repair/SONAR-REPAIR-07-current-review-planning.md`

Closure:

- Create this plan and the remaining atomic task files for the current `review.md` findings.

### Wave 8: Final Evidence Atomicity

Task: `tasks/sonar-repair/SONAR-REPAIR-08-final-evidence-atomicity.md`

Closure:

- Supersede the non-atomic final verification path with a new final verification task that writes generated rule outputs to `/tmp`.
- Update the final review report to reference the superseding evidence.

### Wave 9: Language Warning And Guide Docs

Task: `tasks/sonar-repair/SONAR-REPAIR-09-language-warning-docs.md`

Closure:

- Add a warning when internal language-key detection fails.
- Update the VS Code guide to show JSON, XML, and CSV prepared snapshot imports.

### Wave 10: Public Pack Acceptance Evidence

Task: `tasks/sonar-repair/SONAR-REPAIR-10-public-pack-acceptance.md`

Closure:

- Re-review the public-pack finding against `SonarSkillgoal.md` and current source evidence.
- Record that the committed pack is a seed and that production public coverage uses `import-public-snapshot`.

### Wave 11: Final Current Review

Task: `tasks/sonar-repair/SONAR-REPAIR-11-final-current-review.md`

Closure:

- Run current-state verification and produce an updated `review.md`/final review note that maps every current finding to evidence.

## Dependency Order

1. `SONAR-REPAIR-07-CURRENT-REVIEW-PLANNING`
2. `SONAR-REPAIR-08-FINAL-EVIDENCE-ATOMICITY`
3. `SONAR-REPAIR-09-LANGUAGE-WARNING-DOCS`
4. `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`
5. `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

Shared ownership files are serialized by this order.

## Stop Conditions

- Stop a coding task when the RED test does not fail for the intended behavior.
- Stop public-pack expansion when traceable rule data is unavailable through local files or an approved fetch.
- Stop when an evidence gate detects files outside the active task allowlist.
