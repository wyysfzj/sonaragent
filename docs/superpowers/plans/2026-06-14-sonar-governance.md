# Sonar Governance Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local Sonar JVM rules governance package that works offline from committed public defaults and can sync internal SonarQube rules with parameterized secrets.

**Architecture:** Use Python 3.11 standard-library scripts with JSON inputs and deterministic Markdown outputs. Keep rule export and normalization in `scripts/sonar_export_rules.py`; keep scanning, issue pulling, and no-new-issue verification as small helper scripts. Store committed public fallback data under `.ai-governance/sonar/default-rules/` and generated active rules under `.ai-governance/sonar/rules/`.

**Tech Stack:** Python 3.11 standard library, shell, Markdown, JSON, `unittest`.

---

## Story Shape

- shared_file_density: low
- prereq_dependency_density: low
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## File Structure

- `scripts/sonar_export_rules.py`: CLI for public export, internal export, auto fallback, snapshot import, summarization, validation, normalization, pagination, redaction, and sync evidence.
- `scripts/sonar_scan.sh`: portable Sonar scanner wrapper for Maven, Gradle, or `sonar-scanner`.
- `scripts/sonar_pull_issues.py`: internal SonarQube issue export helper with fixture mode for tests and examples.
- `scripts/sonar_verify_no_new_issues.py`: compares baseline and latest issue snapshots.
- `.ai-governance/sonar/default-rules/*`: committed offline public JVM rule pack.
- `.ai-governance/sonar/config.example.json`: placeholder-only internal config template.
- `.skills/sonar-quality-guard/SKILL.md`: local skill workflow for Sonar-aware JVM coding.
- `.agents/*.md`: sync, remediation, and vibe coding agent workflows.
- `.github/copilot-instructions.md`: VS Code Copilot repository instructions.
- `docs/*.md`: user guide and governance architecture.
- `tests/test_sonar_export_rules.py`: stdlib tests for export, normalization, fallback, redaction, pagination, summaries, and validation.
- `tests/fixtures/sonar/*`: public, internal, and issue fixtures.

## Task 1: Atomic Gate Setup

**Files:**
- Create: `tasks/SONAR-GOV-001.md`
- Create: `docs/superpowers/plans/2026-06-14-sonar-governance.md`

- [ ] **Step 1: Write the atomic task wrapper**

Include exact closure, explicit non-closure, follow-up IDs, allowed files, verification commands, and evidence path.

- [ ] **Step 2: Verify the task wrapper**

Run: `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/SONAR-GOV-001.md`

Expected: `Atomic task check PASS`.

- [ ] **Step 3: Initialize evidence**

Run: `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py init SONAR-GOV-001 --task-file tasks/SONAR-GOV-001.md --allowlist AGENTS.md --allowlist SonarSkillgoal.md --allowlist tasks/SONAR-GOV-001.md --allowlist docs/superpowers/plans/2026-06-14-sonar-governance.md --allowlist scripts/** --allowlist .ai-governance/sonar/** --allowlist .skills/sonar-quality-guard/SKILL.md --allowlist .agents/** --allowlist .github/copilot-instructions.md --allowlist docs/vscode-copilot-sonar-guide.md --allowlist docs/sonar-agent-governance.md --allowlist tests/**`

Expected: evidence initialized under `artifacts/SONAR-GOV-001/`.

## Task 2: Tests and Fixtures First

**Files:**
- Create: `tests/test_sonar_export_rules.py`
- Create: `tests/fixtures/sonar/internal_qualityprofiles_search.json`
- Create: `tests/fixtures/sonar/internal_rules_search_java.json`
- Create: `tests/fixtures/sonar/public_jvm_rules_snapshot.json`
- Create: `tests/fixtures/sonar/internal_issues_search.json`
- Create: `tests/fixtures/sonar/baseline_issues.json`
- Create: `tests/fixtures/sonar/latest_issues.json`

- [ ] **Step 1: Write tests before implementation**

Cover public default load, internal fixture normalization, auto fallback, auto internal selection, JVM language filtering, language key overrides, token redaction, pagination, Markdown generation, and validation failure.

- [ ] **Step 2: Verify RED**

Run: `python3 -m unittest discover -s tests -v`

Expected: failure because scripts do not exist yet.

## Task 3: Export Script

**Files:**
- Create: `scripts/sonar_export_rules.py`

- [ ] **Step 1: Implement minimal production code to satisfy tests**

Implement argparse subcommands: `export`, `refresh-public`, `import-public-snapshot`, `summarize`, and `validate`.

- [ ] **Step 2: Run tests**

Run: `python3 -m unittest discover -s tests -v`

Expected: pass.

- [ ] **Step 3: Run public export smoke**

Run: `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir .ai-governance/sonar/rules --default-rules-dir .ai-governance/sonar/default-rules`

Expected: writes raw, normalized, distilled, and evidence files.

- [ ] **Step 4: Validate generated rules**

Run: `python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules`

Expected: success.

## Task 4: Helper Scripts

**Files:**
- Create: `scripts/sonar_scan.sh`
- Create: `scripts/sonar_pull_issues.py`
- Create: `scripts/sonar_verify_no_new_issues.py`

- [ ] **Step 1: Implement issue pull fixture and live modes**

Support project key, severity, language, status filters, JSON output, Markdown output, pagination, and redaction.

- [ ] **Step 2: Implement no-new-issues comparison**

Fail on configured new severities with optional language filter and new-code-only mode.

- [ ] **Step 3: Implement portable scan wrapper**

Detect Maven, Gradle, or `sonar-scanner`; do not require a single build tool.

- [ ] **Step 4: Run script checks**

Run issue pull and no-new-issue commands from `tasks/SONAR-GOV-001.md`, plus `bash -n scripts/sonar_scan.sh`.

Expected: commands pass with fixtures.

## Task 5: Rules Pack, Skill, Agents, and Docs

**Files:**
- Create: `.ai-governance/sonar/config.example.json`
- Create: `.ai-governance/sonar/default-rules/*`
- Create: `.skills/sonar-quality-guard/SKILL.md`
- Create: `.agents/sonar-rules-sync-agent.md`
- Create: `.agents/sonar-remediation-agent.md`
- Create: `.agents/sonar-vibe-coding-agent.md`
- Create: `.github/copilot-instructions.md`
- Create: `docs/vscode-copilot-sonar-guide.md`
- Create: `docs/sonar-agent-governance.md`
- Modify: `AGENTS.md`

- [ ] **Step 1: Generate committed public default rules**

Use fixture snapshot import or direct public export to create default raw, normalized, metadata, and summary files covering Java, Kotlin, Groovy, and Scala.

- [ ] **Step 2: Write skill and agent workflows**

Include public versus internal precedence, JVM scope, confidentiality, safe remediation, and verification commands.

- [ ] **Step 3: Write Copilot and governance docs**

Include setup, internal sync, public refresh/import, Copilot Chat, Agent mode, Codex CLI, scan, remediation, verification, security, troubleshooting, and language-specific prompts.

- [ ] **Step 4: Update repo instructions**

Record Python verification commands and Sonar governance workflow in `AGENTS.md`.

## Task 6: Evidence and Final Gate

**Files:**
- Create: `.ai-governance/sonar/evidence/implementation-report.md`
- Modify: `artifacts/SONAR-GOV-001/**`

- [ ] **Step 1: Run evidence-wrapped checks**

Run lint/smoke checks and tests through `evidence_gate.py run`.

- [ ] **Step 2: Write implementation report**

Include files created, commands run, tests run, sample public export output, sample internal fixture normalization output, counts by language and severity, limitations, and CI next steps.

- [ ] **Step 3: Finalize and validate evidence**

Run: `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py finalize SONAR-GOV-001 --status PASS`

Then run: `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-GOV-001`

Expected: `Task Gate PASS`.
