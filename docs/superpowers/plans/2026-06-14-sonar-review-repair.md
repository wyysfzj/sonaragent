# Sonar Review Repair Plan

Date: 2026-06-14

## Objective

Fully resolve every finding in `review.md` so the Sonar governance implementation satisfies `SonarSkillgoal.md`, with repo-wide process compliance from `AGENTS.md` and `MEMORY.md`.

## Brainstorming Result

Intent:

- Repair implementation gaps, not expand scope beyond `SonarSkillgoal.md`.
- Preserve stdlib-only Python and local offline operation.
- Keep private Sonar data parameterized and redacted.
- Produce evidence that can be reviewed from `artifacts/<TASK-ID>/`.

Success criteria:

- `review.md` Critical, Major, and Minor findings are fixed or re-reviewed with concrete evidence.
- New tests prove each repaired behavior.
- Every coding wave follows RED-GREEN-REFACTOR and Atomic Evidence Gates.
- `SONAR-GOV-001` has a non-empty reviewable patch even though the repository has no baseline commit.
- `MEMORY.md` records the repair waves, decisions, evidence paths, and remaining follow-ups.

Constraints:

- No hardcoded internal URL, token, project key, profile key, or private rule content.
- No fabricated public Sonar rules. Public rule data must come from a traceable source or an importer path must make the source requirement explicit.
- No non-stdlib Python runtime dependency.
- No unrelated refactor.

## Grill-Me Decision Questions

1. Should explicit profile keys override project active rules?
   - Answer: No. Source precedence is fixed by `SonarSkillgoal.md`: internal project active rules, then internal explicit profile rules, then public defaults.

2. Should explicit language-key config override API-detected language keys?
   - Answer: Yes. Language key precedence is config override, then internal API detection, then default mapping.

3. Should a small hand-authored default pack be kept as production public rules?
   - Answer: No. The public pack must be traceable. If a full prepared snapshot cannot be obtained in this workspace, the importer path must state that condition and avoid made-up rule content.

4. Should validation remain a smoke check?
   - Answer: No. Validation must check the generated structure and consistency because downstream agents consume several files, not only `active-rules.json`.

5. Should helper defaults require explicit `--fail-on MAJOR`?
   - Answer: No. The default no-new-issues gate should include BLOCKER, CRITICAL, and MAJOR to match the spec wording.

## Diagnose Feedback Loops

- Evidence gap loop: prove the original patch is empty, identify why untracked files were missed, create a reviewable add-file patch, validate both old and new evidence.
- Internal sync loop: write failing tests for project-profile precedence and language-key detection, then repair the minimal branch logic.
- Importer loop: write failing tests for XML and CSV snapshots, then add stdlib parsers and normalize them through the existing schema.
- Validation loop: create missing and stale generated-file cases, then harden `validate_rules_dir`.
- Helper loop: create failing tests for issue language mapping and default severity behavior, then align helpers.

## Wave Decomposition

### Wave 1: Evidence Repair

Task: `tasks/sonar-repair/SONAR-REPAIR-01-evidence.md`

Fixes:

- Critical: empty `artifacts/SONAR-GOV-001/git/diff.patch`.

Output:

- Non-empty `SONAR-GOV-001` patch showing untracked implementation content.
- Fresh evidence under `artifacts/SONAR-REPAIR-01/`.

### Wave 2: Internal Precedence And Language Detection

Task: `tasks/sonar-repair/SONAR-REPAIR-02-internal.md`

Fixes:

- Critical: project active rules must take precedence over explicit profile rules.
- Major: detect internal language keys when the API exposes them.

Output:

- Tests and implementation for rule-source precedence.
- Tests and implementation for language-key detection and override priority.

### Wave 3: Snapshot Importer And Public Pack

Task: `tasks/sonar-repair/SONAR-REPAIR-03-snapshot.md`

Fixes:

- Major: JSON/XML/CSV snapshot importer support.
- Major: replace the demo public pack with traceable public JVM rule data, or document a compliant importer path without inventing rules when no traceable snapshot is available.

Output:

- JSON, XML, and CSV importer tests and implementation.
- Public pack metadata with provenance and rule counts.

### Wave 4: Validation Hardening

Task: `tasks/sonar-repair/SONAR-REPAIR-04-validate.md`

Fixes:

- Major: validate full generated rule pack structure, schema, by-language consistency, by-severity consistency, distilled summaries, and sync evidence.
- Major: test missing and stale generated-file failure cases.

Output:

- Hardened `validate`.
- Tests proving failure on missing or stale generated files.

### Wave 5: Issue Helpers And Cleanup

Task: `tasks/sonar-repair/SONAR-REPAIR-05-helpers.md`

Fixes:

- Minor: remove unused imports.
- Minor: apply language-key overrides in live issue pull filtering.
- Minor: default no-new-issues severity set includes MAJOR.
- Major test gaps for `--no-fallback`, no-new-issues failure path, and issue language key override.

Output:

- Helper tests and small implementation changes.

### Wave 6: Final Integration And Review Evidence

Task: `tasks/sonar-repair/SONAR-REPAIR-06-final.md`

Fixes:

- Final review evidence and memory.

Output:

- Full test run, exports, validation, summaries, helper commands, evidence gate validations.
- Final review note showing every `review.md` finding resolved or re-reviewed.

## Dependency Order

1. `SONAR-REPAIR-01-EVIDENCE`
2. `SONAR-REPAIR-02-INTERNAL`
3. `SONAR-REPAIR-03-SNAPSHOT`
4. `SONAR-REPAIR-04-VALIDATE`
5. `SONAR-REPAIR-05-HELPERS`
6. `SONAR-REPAIR-06-FINAL`

Shared files are serialized by this order. `scripts/sonar_export_rules.py` is owned by waves 2, 3, and 4 in sequence. `tests/test_sonar_export_rules.py` is owned by waves 2 through 5 in sequence.

## Review Finding Coverage

- Empty evidence patch: Wave 1.
- Internal precedence: Wave 2.
- Public pack or importer path: Wave 3.
- JSON/XML/CSV importer: Wave 3.
- Internal language-key detection: Wave 2.
- Validation depth: Wave 4.
- Missing tests: Waves 2 through 5.
- Unused import: Wave 5.
- Issue language filtering overrides: Wave 5.
- No-new-issues default severity: Wave 5.

## Stop Conditions

- Stop a coding wave if its RED test cannot be made to fail for the intended behavior.
- Stop a public pack update if no traceable public snapshot source is available locally or through an approved fetch path.
- Stop if an evidence gate detects out-of-scope files.
