# Memory

## 2026-06-14 - Global Agent Workflow Governance

- Decision: future non-trivial work in this repository must follow the Superpowers Execution Loop: skill check, Brainstorming, Planning, atomic tasking, execution with verification, and memory update.
- Decision: coding tasks are atomic by default and require task files under `tasks/` unless the prompt explicitly authorizes a trivial-work bypass.
- Decision: coding changes require strict TDD RED-GREEN-REFACTOR and Atomic Evidence Gates before PASS claims.
- Decision: large tasks must be split into waves before coding starts, with explicit closure, non-closure, allowed files, verification commands, evidence path, and dependency ordering.
- Decision: mattpocock `grill-me` style questioning is required for important plans and ambiguous decisions; `diagnose` is required for bugs, regressions, evidence gaps, and suspicious behavior.
- Decision: YAGNI and surgical changes are mandatory for every task.
- Reason: the previous Sonar governance implementation showed that a broad task can pass shallow checks while still leaving Spec and evidence gaps. The repository now treats process discipline as a default guardrail against vibe coding.
- Affected scope: `AGENTS.md`, future `tasks/**`, future `artifacts/<TASK-ID>/`, and future major-task/session memory updates.
- Evidence path: `artifacts/PROCESS-GOV-001/`
- Follow-up tasks: None

## 2026-06-14 - Sonar Review Repair Planning

- Decision: repair `review.md` findings through serialized atomic waves instead of one broad implementation pass.
- Decision: coding waves will follow strict RED-GREEN-REFACTOR and Atomic Evidence Gates before any PASS claim.
- Decision: public Sonar rule content must be traceable or imported from a prepared snapshot source; invented public rule content is out of scope.
- Decision: language-key precedence is explicit config override, then internal API detection, then defaults; rule-source precedence is internal project active rules, then internal explicit profile rules, then public defaults.
- Reason: `review.md` found critical evidence and precedence gaps plus major importer, validation, public-pack, and test coverage gaps. The repair needs wave ownership to keep changes surgical and auditable.
- Affected scope: `tasks/sonar-repair/**`, `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`, future `artifacts/SONAR-REPAIR-*/`, and the Sonar governance implementation files named in those task files.
- Evidence path: `artifacts/SONAR-REPAIR-00/`
- Follow-up tasks: `SONAR-REPAIR-01-EVIDENCE`, `SONAR-REPAIR-02-INTERNAL`, `SONAR-REPAIR-03-SNAPSHOT`, `SONAR-REPAIR-04-VALIDATE`, `SONAR-REPAIR-05-HELPERS`, `SONAR-REPAIR-06-FINAL`

## 2026-06-14 - SONAR-REPAIR-01 Evidence Repair

- Decision: repaired `artifacts/SONAR-GOV-001/git/diff.patch` by generating add-file diffs for the original Sonar governance deliverables.
- Reason: the repository has no baseline commit, so the original `git diff` captured no untracked implementation files and produced a zero-byte patch.
- Affected scope: `artifacts/SONAR-GOV-001/git/diff.patch`, `artifacts/SONAR-GOV-001/summary.md`, `artifacts/SONAR-REPAIR-01/`
- Evidence path: `artifacts/SONAR-REPAIR-01/`
- Follow-up tasks: `SONAR-REPAIR-02-INTERNAL`, `SONAR-REPAIR-03-SNAPSHOT`, `SONAR-REPAIR-04-VALIDATE`, `SONAR-REPAIR-05-HELPERS`, `SONAR-REPAIR-06-FINAL`

## 2026-06-14 - SONAR-REPAIR-02 Internal Precedence And Language Keys

- Decision: internal export now queries project quality profiles before using explicit profile keys when a project key is configured.
- Decision: explicit profile keys remain fallback when no project profile is resolved or project lookup fails.
- Decision: internal language-key detection uses `/api/languages/list` when available, while explicit `language_key_overrides` remain highest priority.
- Reason: `review.md` identified reversed source precedence and missing internal language-key detection against `SonarSkillgoal.md`.
- Affected scope: `scripts/sonar_export_rules.py`, `tests/test_sonar_export_rules.py`, `tests/fixtures/sonar/internal_languages.json`
- Evidence path: `artifacts/SONAR-REPAIR-02/`
- Follow-up tasks: `SONAR-REPAIR-03-SNAPSHOT`, `SONAR-REPAIR-04-VALIDATE`, `SONAR-REPAIR-05-HELPERS`, `SONAR-REPAIR-06-FINAL`

## 2026-06-14 - SONAR-REPAIR-03 Snapshot Importer

- Decision: `import-public-snapshot` supports JSON, XML, and CSV using Python stdlib parsers.
- Decision: the committed public default metadata now records snapshot format, input path, provenance, and that the current pack is an offline fallback seed.
- Decision: no larger public rule corpus was invented after shell fetches for public SonarSource snapshots failed in this environment.
- Reason: `review.md` required JSON/XML/CSV importer support and either traceable public rule data or a compliant importer path without fabricated rule content.
- Affected scope: `scripts/sonar_export_rules.py`, `.ai-governance/sonar/default-rules/**`, `tests/test_sonar_export_rules.py`, `tests/fixtures/sonar/public_jvm_rules_snapshot.*`
- Evidence path: `artifacts/SONAR-REPAIR-03/`
- Follow-up tasks: `SONAR-REPAIR-04-VALIDATE`, `SONAR-REPAIR-05-HELPERS`, `SONAR-REPAIR-06-FINAL`

## 2026-06-14 - SONAR-REPAIR-04 Validation Hardening

- Decision: `validate` now checks required raw, normalized, distilled, and sync-evidence files.
- Decision: `validate` compares by-language and by-severity generated files to `active-rules.json`.
- Decision: `validate` checks sync-report counts and verifies distilled summaries mention active rules.
- Reason: `review.md` found that validation could pass when generated files were missing or stale.
- Affected scope: `scripts/sonar_export_rules.py`, `tests/test_sonar_export_rules.py`, `.ai-governance/sonar/rules/**`
- Evidence path: `artifacts/SONAR-REPAIR-04/`
- Follow-up tasks: `SONAR-REPAIR-05-HELPERS`, `SONAR-REPAIR-06-FINAL`

## 2026-06-14 - SONAR-REPAIR-05 Helper Defaults And Cleanup

- Decision: live issue pulls convert requested canonical languages to Sonar language keys and canonicalize returned issue languages.
- Decision: `sonar_verify_no_new_issues.py` defaults to `BLOCKER,CRITICAL,MAJOR`.
- Decision: unused `shutil` import was removed from `sonar_export_rules.py`.
- Reason: `review.md` identified helper language-key drift, default severity mismatch, and unused import cleanup.
- Affected scope: `scripts/sonar_export_rules.py`, `scripts/sonar_pull_issues.py`, `scripts/sonar_verify_no_new_issues.py`, `tests/test_sonar_export_rules.py`
- Evidence path: `artifacts/SONAR-REPAIR-05/`
- Follow-up tasks: `SONAR-REPAIR-06-FINAL`

## 2026-06-14 - SONAR-REPAIR-06 Final Integration

- Decision: final repair conclusion is CONDITIONAL PASS because the public rule-pack gap is resolved through the importer-path clause rather than by committing a fuller public corpus.
- Decision: final report maps every `review.md` finding to repair evidence and verification logs.
- Reason: all critical behavior and evidence gaps are fixed, tests pass, and repair evidence gates validate.
- Affected scope: `.ai-governance/sonar/evidence/final-review-report.md`, `.ai-governance/sonar/evidence/implementation-report.md`, `review.md`, `MEMORY.md`
- Evidence path: `artifacts/SONAR-REPAIR-06/`
- Follow-up tasks: import a fuller traceable public JVM Sonar snapshot when a prepared source is available.

## 2026-06-14 - SONAR-REVIEW-001 Current Gap Audit

- Decision: current review conclusion is FAIL due to evidence atomicity, not due to primary script behavior.
- Decision: behavior fixes for internal precedence, language detection, importer formats, validation, and helper defaults are accepted by tests and current validation.
- Decision: `SONAR-REPAIR-06` must be returned to Implementer because final verification commands wrote `.ai-governance/sonar/rules/**` outside its allowed files.
- Reason: user requested strict Superpowers, mattpocock, and atomic-evidence-gates review against `SonarSkillgoal.md`.
- Affected scope: `review.md`, `artifacts/SONAR-REVIEW-001/`
- Evidence path: `artifacts/SONAR-REVIEW-001/`
- Follow-up tasks: fix `SONAR-REPAIR-06` evidence atomicity; decide whether to import a fuller public JVM rule snapshot or formally accept seed plus importer as conditional scope.

## 2026-06-14 - SONAR-REPAIR-07 Current Review Repair Planning

- Decision: current review repair is split into four serialized follow-up waves after planning: final evidence atomicity, language warning/docs, public-pack acceptance evidence, and final current review.
- Decision: final verification commands must write generated rule outputs to `/tmp` unless the active task allowlist includes generated rule files.
- Decision: the public rule-pack finding must not be closed by inventing Sonar rule content; it must be closed by a traceable prepared snapshot or by explicit importer-path acceptance evidence.
- Reason: `review.md` currently fails on strict atomicity and still lists public pack, docs, warning, and dot-dir evidence concerns.
- Affected scope: `docs/superpowers/plans/2026-06-14-sonar-current-review-repair.md`, `tasks/sonar-repair/SONAR-REPAIR-07-current-review-planning.md`, `tasks/sonar-repair/SONAR-REPAIR-08-final-evidence-atomicity.md`, `tasks/sonar-repair/SONAR-REPAIR-09-language-warning-docs.md`, `tasks/sonar-repair/SONAR-REPAIR-10-public-pack-acceptance.md`, `tasks/sonar-repair/SONAR-REPAIR-11-final-current-review.md`
- Evidence path: `artifacts/SONAR-REPAIR-07/`
- Follow-up tasks: `SONAR-REPAIR-08-FINAL-EVIDENCE-ATOMICITY`, `SONAR-REPAIR-09-LANGUAGE-WARNING-DOCS`, `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`, `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## 2026-06-14 - SONAR-REPAIR-08 Final Evidence Atomicity

- Decision: `SONAR-REPAIR-06` final verification is superseded for atomicity by `SONAR-REPAIR-08`.
- Decision: final verification export and summarize commands now use `/tmp/sonar-repair-08-rules` for the new evidence wave.
- Reason: current `review.md` found that `SONAR-REPAIR-06` wrote `.ai-governance/sonar/rules/**` outside its allowed files.
- Affected scope: `tasks/sonar-repair/SONAR-REPAIR-06-final.md`, `.ai-governance/sonar/evidence/final-review-report.md`
- Evidence path: `artifacts/SONAR-REPAIR-08/`
- Follow-up tasks: `SONAR-REPAIR-09-LANGUAGE-WARNING-DOCS`, `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`, `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## 2026-06-14 - SONAR-REPAIR-09 Language Warning And Guide Docs

- Decision: internal language-key detection failures now add a sync warning instead of silently falling back to defaults and explicit overrides.
- Decision: the VS Code Copilot guide now shows JSON, XML, and CSV prepared snapshot import commands.
- Reason: current `review.md` listed missing language-detection failure observability and guide drift as Minor findings.
- Affected scope: `scripts/sonar_export_rules.py`, `tests/test_sonar_export_rules.py`, `docs/vscode-copilot-sonar-guide.md`
- Evidence path: `artifacts/SONAR-REPAIR-09/`
- Follow-up tasks: `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`, `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## 2026-06-14 - SONAR-REPAIR-10 Public Pack Acceptance Evidence

- Decision: the committed public default pack is documented as an offline fallback seed, not a full public Sonar JVM corpus.
- Decision: production public-rule coverage is tied to `import-public-snapshot` with prepared JSON, XML, or CSV snapshots.
- Decision: no public Sonar rule content was invented to inflate the seed.
- Reason: current `review.md` listed the 4-rule public pack as a Major gap unless the importer-path acceptance was explicit and evidence-backed.
- Affected scope: `.ai-governance/sonar/evidence/implementation-report.md`, `.ai-governance/sonar/evidence/final-review-report.md`, `docs/sonar-agent-governance.md`
- Evidence path: `artifacts/SONAR-REPAIR-10/`
- Follow-up tasks: `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## 2026-06-14 - SONAR-REPAIR-11 Final Current Review

- Decision: final current review conclusion is CONDITIONAL PASS.
- Decision: no Critical, Major blocker, or Minor issue remains open in `review.md`.
- Decision: public pack breadth remains conditional because the committed default pack is a seed; a fuller traceable public snapshot is the path to unconditional PASS.
- Reason: current tests, `/tmp` export/validate, helper checks, shell lint, and evidence gates for `SONAR-REPAIR-07` through `SONAR-REPAIR-10` passed.
- Affected scope: `review.md`, `.ai-governance/sonar/evidence/final-review-report.md`
- Evidence path: `artifacts/SONAR-REPAIR-11/`
- Follow-up tasks: import a fuller traceable public JVM Sonar snapshot to upgrade from CONDITIONAL PASS to PASS.

## 2026-06-14 - SONAR-PACK-12 Public Pack Upgrade Planning

- Decision: upgrade from CONDITIONAL PASS to PASS through serialized public-pack waves: source discovery, importer compatibility, pack generation, validation/docs, and final review.
- Decision: the source discovery wave must BLOCK if no official or traceable public JVM Sonar rule source is available.
- Decision: generated active rules remain verification outputs under `/tmp`; the committed target is `.ai-governance/sonar/default-rules/**`.
- Reason: the remaining `SonarSkillgoal.md` gap is the 4-rule offline seed public default pack.
- Affected scope: `docs/superpowers/plans/2026-06-14-sonar-public-pack-upgrade.md`, `tasks/sonar-public-pack/SONAR-PACK-12-planning.md`, `tasks/sonar-public-pack/SONAR-PACK-13-source-discovery.md`, `tasks/sonar-public-pack/SONAR-PACK-14-importer-compatibility.md`, `tasks/sonar-public-pack/SONAR-PACK-15-public-pack-generation.md`, `tasks/sonar-public-pack/SONAR-PACK-16-validation-docs.md`, `tasks/sonar-public-pack/SONAR-PACK-17-final-review.md`
- Evidence path: `artifacts/SONAR-PACK-12/`
- Follow-up tasks: `SONAR-PACK-13-SOURCE-DISCOVERY`, `SONAR-PACK-14-IMPORTER-COMPATIBILITY`, `SONAR-PACK-15-PUBLIC-PACK-GENERATION`, `SONAR-PACK-16-VALIDATION-DOCS`, `SONAR-PACK-17-FINAL-REVIEW`

## 2026-06-14 - SONAR-PACK-13 Source Discovery

- Decision: use the public SonarCloud rules API with `organization=sonarsource` and language keys `java,kotlin,groovy,scala` as the traceable source for the upgraded public JVM default pack.
- Decision: public SonarCloud uses `groovy` as the public Groovy language key; internal configuration can still use `grvy` overrides where needed.
- Reason: source probes found 1041 combined JVM rules and pagination support from an official public JSON API.
- Affected scope: `.ai-governance/sonar/evidence/public-rules-source-decision.md`
- Evidence path: `artifacts/SONAR-PACK-13/`
- Follow-up tasks: `SONAR-PACK-14-IMPORTER-COMPATIBILITY`, `SONAR-PACK-15-PUBLIC-PACK-GENERATION`, `SONAR-PACK-16-VALIDATION-DOCS`, `SONAR-PACK-17-FINAL-REVIEW`

## 2026-06-14 - SONAR-PACK-14 Importer Compatibility

- Decision: use the default SonarCloud rules search response for pack generation; the `f=htmlDesc,mdDesc` search variant omits core rule metadata in this API response.
- Decision: normalize SonarCloud `sysTags` into the existing normalized `tags` field when explicit `tags` are absent.
- Reason: compatibility probes showed the selected source imports, exports, and validates through the existing public snapshot path after preserving `sysTags`.
- Affected scope: `scripts/sonar_export_rules.py`, `tests/test_sonar_export_rules.py`
- Evidence path: `artifacts/SONAR-PACK-14/`
- Follow-up tasks: `SONAR-PACK-15-PUBLIC-PACK-GENERATION`, `SONAR-PACK-16-VALIDATION-DOCS`, `SONAR-PACK-17-FINAL-REVIEW`

## 2026-06-14 - SONAR-PACK-15 Public Pack Generation

- Decision: replaced the 4-rule public default seed with a committed 1041-rule public JVM pack imported from the public SonarCloud rules API under `organization=sonarsource`.
- Decision: committed default-pack metadata records source URL/template, retrieval timestamp, JSON format, transformation path, counts by language, counts by severity, and an explicit committed-pack statement.
- Decision: committed pack coverage is Java 763, Kotlin 175, Groovy 62, and Scala 41 rules.
- Reason: the remaining unconditional PASS gap required a usable, traceable public JVM default pack instead of a demo seed or importer-only acceptance.
- Affected scope: `.ai-governance/sonar/default-rules/**`, `tests/test_sonar_export_rules.py`
- Evidence path: `artifacts/SONAR-PACK-15/`
- Follow-up tasks: `SONAR-PACK-16-VALIDATION-DOCS`, `SONAR-PACK-17-FINAL-REVIEW`

## 2026-06-14 - SONAR-PACK-16 Validation And Docs

- Decision: current docs and evidence now describe the committed 1041-rule public SonarCloud JVM default pack instead of the superseded compact fallback condition.
- Decision: public-pack refresh guidance still uses `import-public-snapshot` with prepared JSON, XML, or CSV snapshots.
- Reason: the docs and evidence reports needed to align with the upgraded committed default pack before the final PASS review.
- Affected scope: `docs/sonar-agent-governance.md`, `docs/vscode-copilot-sonar-guide.md`, `.ai-governance/sonar/evidence/implementation-report.md`, `.ai-governance/sonar/evidence/final-review-report.md`
- Evidence path: `artifacts/SONAR-PACK-16/`
- Follow-up tasks: `SONAR-PACK-17-FINAL-REVIEW`

## 2026-06-14 - SONAR-PACK-17 Final Public Pack Review

- Decision: final `review.md` conclusion is PASS because the committed public default pack is now a traceable 1041-rule public SonarCloud JVM pack covering Java, Kotlin, Groovy, and Scala.
- Decision: final verification uses `/tmp/sonar-public-pack-final` for generated active rules and does not write verification outputs into `.ai-governance/sonar/rules/**`.
- Reason: all public-pack upgrade tasks validated, full tests passed, export/validate/summarize passed, and stale conditional public-pack wording was removed from current docs/evidence.
- Affected scope: `review.md`, `.ai-governance/sonar/evidence/final-review-report.md`, `MEMORY.md`
- Evidence path: `artifacts/SONAR-PACK-17/`
- Follow-up tasks: refresh the committed public pack through `import-public-snapshot` when a newer traceable public snapshot is required.

## 2026-06-14 - SONAR-REVIEW-002 Current Gap Audit

- Decision: current `review.md` conclusion is FAIL despite the 1041-rule default pack passing, because `.ai-governance/sonar/rules/**` remains a stale 4-rule active KB.
- Decision: the stale active KB is a Major Spec Compliance gap because the skill and VS Code guide direct agents to read `.ai-governance/sonar/rules/distilled/sonar-rules-summary.md` and `active-rules.json`.
- Decision: `validate` currently passes the stale active KB because it checks generated-tree consistency but not freshness against current default-pack metadata.
- Reason: user requested a fresh Reviewer Agent audit against `SonarSkillgoal.md` using Superpowers, grill-me, diagnose, and atomic-evidence-gates.
- Affected scope: `review.md`, `tasks/sonar-review/SONAR-REVIEW-002-current-gap-audit.md`, `artifacts/SONAR-REVIEW-002/`
- Evidence path: `artifacts/SONAR-REVIEW-002/`
- Follow-up tasks: create an implementer task to regenerate `.ai-governance/sonar/rules/**` from the 1041-rule default pack and add freshness validation.

## 2026-06-14 - SONAR-PACK-18 Active KB Sync

- Decision: regenerated the committed active local Sonar rules knowledge base from the committed 1041-rule public SonarCloud JVM default pack.
- Decision: added a committed-state freshness regression test comparing default metadata, active rules, and active sync-report counts.
- Decision: current `review.md` conclusion is PASS because `.ai-governance/sonar/rules/**` now contains 1041 public-default rules with Java/Kotlin/Groovy/Scala and severity counts matching `.ai-governance/sonar/default-rules/metadata.json`.
- Reason: `SONAR-REVIEW-002` found the default pack was upgraded but the direct-consumption active KB remained the stale 4-rule output.
- Affected scope: `tasks/sonar-public-pack/SONAR-PACK-18-active-kb-sync.md`, `tests/test_sonar_export_rules.py`, `.ai-governance/sonar/rules/**`, `review.md`, `MEMORY.md`
- Evidence path: `artifacts/SONAR-PACK-18/`
- Follow-up tasks: None

## 2026-06-14 - SONAR-REVIEW-003 Current Gap Audit

- Decision: current `review.md` conclusion is PASS after a fresh Reviewer Agent audit against `SonarSkillgoal.md`.
- Decision: no Critical or Major GAP remains open; public default pack, committed active KB, internal precedence, language-key handling, importer formats, validation, helpers, skill, agents, docs, tests, and current evidence gates are accepted.
- Decision: one Minor evidence-doc freshness issue remains: `.ai-governance/sonar/evidence/implementation-report.md` still says 25 tests and `.ai-governance/sonar/evidence/final-review-report.md` does not mention `SONAR-PACK-18`.
- Reason: user requested a structured Superpowers + grill-me/diagnose + atomic-evidence-gates review of current implementation versus `SonarSkillgoal.md`.
- Affected scope: `tasks/sonar-review/SONAR-REVIEW-003-current-gap-audit.md`, `review.md`, `MEMORY.md`, `artifacts/SONAR-REVIEW-003/`
- Evidence path: `artifacts/SONAR-REVIEW-003/`
- Follow-up tasks: optional doc-only evidence refresh for `.ai-governance/sonar/evidence/implementation-report.md` and `.ai-governance/sonar/evidence/final-review-report.md`.

## 2026-06-14 - SONAR-DOC-001 VS Code Copilot Sonar Guide Enhancement

- Decision: expanded `docs/vscode-copilot-sonar-guide.md` into a full install-to-use operator guide for VS Code Copilot plus local Sonar governance.
- Decision: the guide now documents prerequisites, public default setup, internal SonarQube setup, precedence, language-key behavior, VS Code Copilot Chat, Agent mode, daily workflows, prompt library, command reference, troubleshooting, security, evidence, and maintenance.
- Decision: the guide references the current 1041-rule public-default active KB with Java 763, Kotlin 175, Groovy 62, and Scala 41 rule counts.
- Reason: the previous guide lagged behind the final current implementation and was too brief for a new developer to install, configure, validate, and use the workflow end to end.
- Affected scope: `tasks/sonar-docs/SONAR-DOC-001-vscode-copilot-guide-enhancement.md`, `docs/vscode-copilot-sonar-guide.md`, `MEMORY.md`, `artifacts/SONAR-DOC-001/`
- Evidence path: `artifacts/SONAR-DOC-001/`
- Follow-up tasks: optional separate evidence-report refresh for the Minor `SONAR-REVIEW-003` freshness note remains outside this doc-only task.
