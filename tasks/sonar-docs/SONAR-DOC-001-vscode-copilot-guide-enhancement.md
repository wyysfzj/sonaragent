# SONAR-DOC-001 - VS Code Copilot Sonar Guide Enhancement

## Objective

Enhance `docs/vscode-copilot-sonar-guide.md` into a complete install-to-use operator guide for VS Code Copilot plus local Sonar governance, aligned with `SonarSkillgoal.md`, current scripts, current rule-pack evidence, `AGENTS.md`, and `MEMORY.md`.

## Exact Closure Slice

- Expand the VS Code Copilot Sonar guide from initial setup through daily usage, including prerequisites, repository setup, public default setup, internal SonarQube setup, VS Code Copilot workflows, daily workflows, prompt library, command reference, troubleshooting, security, evidence, and maintenance.
- Reference the current committed 1041-rule public JVM default pack and active KB behavior, including Java/Kotlin/Groovy/Scala counts.
- Ensure commands and flags match the current implementation of:
  - `scripts/sonar_export_rules.py`
  - `scripts/sonar_scan.sh`
  - `scripts/sonar_pull_issues.py`
  - `scripts/sonar_verify_no_new_issues.py`
- Add deterministic documentation matrix evidence proving the enhanced guide includes all requested sections.
- Update `MEMORY.md` with the decision, evidence path, and follow-up status.

## Explicit Non-Closure

- Do not modify scripts, tests, rule packs, agents, skills, or generated Sonar rule content.
- Do not change internal SonarQube precedence, importer behavior, token handling, scanner behavior, or language-key logic.
- Do not regenerate `.ai-governance/sonar/default-rules/**` or `.ai-governance/sonar/rules/**`.
- Do not repair unrelated evidence-report freshness wording unless it is necessary for this guide to link to accurate current evidence.
- Do not introduce live public internet requirements for normal development.

## Allowed Files

- `tasks/sonar-docs/SONAR-DOC-001-vscode-copilot-guide-enhancement.md`
- `docs/vscode-copilot-sonar-guide.md`
- `MEMORY.md`
- `artifacts/SONAR-DOC-001/**`

## Documentation RED-GREEN Plan

### RED

Run a deterministic documentation matrix audit against the current guide before editing. It should fail because the current guide lacks complete install prerequisites, full public/internal setup details, Agent mode operational detail, language-specific prompts, troubleshooting coverage, security guidance, evidence guidance, and maintenance guidance.

### GREEN

Enhance only `docs/vscode-copilot-sonar-guide.md` so the documentation matrix passes and the guide is accurate against current files and scripts.

### REFACTOR

Only tighten wording, section order, or command presentation after the matrix passes. Do not broaden scope into implementation changes.

## Verification Commands

```bash
python3 -m unittest discover -s tests -v
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
bash -n scripts/sonar_scan.sh
python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-DOC-001
```

## Documentation Matrix Checks

- Guide includes install prerequisites.
- Guide includes public default setup.
- Guide includes internal SonarQube setup.
- Guide includes VS Code Copilot workflow.
- Guide includes Agent mode workflow.
- Guide includes Java/Kotlin/Groovy/Scala prompts.
- Guide includes troubleshooting.
- Guide includes security guidance.
- Guide includes evidence guidance.
- Guide includes maintenance guidance.
- Guide includes current 1041-rule default pack and active KB counts.
- Guide does not present stale 4-rule or CONDITIONAL PASS guidance as current state.

## Evidence Path

`artifacts/SONAR-DOC-001/`

Required evidence:

- `results.jsonl`
- `summary.md`
- non-empty `git/diff.patch`
- command logs
- scope audit
- documentation matrix audit

## Grill-Me Decisions

- What does a new user need before opening VS Code? A local checkout, Python 3.11+, Git, shell access, VS Code plus Copilot extensions, and optional scanner/internal SonarQube credentials depending on workflow.
- What proves setup is working? Active KB validation, current metadata/count inspection, shell syntax validation, and full unit tests.
- What is the public-default path? It uses the committed `.ai-governance/sonar/default-rules/**` pack and can export active rules without live public internet.
- What is the internal path? It uses parameterized SonarQube URL/token/project/profile inputs, redacts secrets, and falls back only when allowed.
- How does Copilot know which rules to read? `.github/copilot-instructions.md` tells Copilot to read `.skills/sonar-quality-guard/SKILL.md` and then the relevant `.ai-governance/sonar/rules/**` distilled/normalized files.
- What should users do on failures? Follow specific diagnosis branches for validation failure, missing scanner, token/config failure, internal API failure, wrong language key, stale active KB, and no-new-issues failure.

## Diagnose Loop

- Reproduce: current guide is short and does not cover all requested install-to-use operator details.
- Minimize: compare guide headings and commands against the requested documentation matrix plus current scripts.
- Hypothesis: implementation is current, but the VS Code guide lags behind the final 1041-rule active KB state and operational workflows.
- Fix: update the guide only.
- Regression: run doc matrix audit plus required verification commands and evidence gate.

## Remaining Follow-Up Task IDs

None expected for this task. Existing evidence-report wording drift from `review.md` remains outside this doc-only closure unless a separate task is requested.
