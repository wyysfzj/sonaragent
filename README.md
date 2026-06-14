# Sonar Agent Governance

Local Sonar governance for AI-assisted JVM coding.

This repository gives Codex, VS Code Copilot, and other coding agents a local Sonar rules knowledge base before they generate, review, or remediate Java, Kotlin, Groovy, or Scala code. It is designed to reduce "vibe coding" by making agents read concrete Sonar rules, follow small-change workflows, and produce auditable evidence.

## Current Status

- Review conclusion: `PASS` in `review.md`.
- Public default pack: 1041 traceable public SonarCloud JVM rules.
- Active local KB: 1041 public-default rules generated from the committed default pack.
- Languages: Java 763, Kotlin 175, Groovy 62, Scala 41.
- Severity counts: BLOCKER 75, CRITICAL 196, MAJOR 491, MINOR 260, INFO 19.
- Normal public-default development does not require live public internet access after checkout.

Rule precedence is:

```text
Internal project active rules > internal explicit profile rules > public default rules
```

## What Is In This Repo

- `.ai-governance/sonar/default-rules/` - committed public JVM Sonar default pack and provenance metadata.
- `.ai-governance/sonar/rules/` - active local normalized rules, grouped rules, distilled summaries, and sync evidence.
- `.skills/sonar-quality-guard/SKILL.md` - local skill for Sonar-aware JVM code generation, review, and remediation.
- `.agents/sonar-rules-sync-agent.md` - rule sync workflow.
- `.agents/sonar-remediation-agent.md` - one-rule/one-file remediation workflow.
- `.agents/sonar-vibe-coding-agent.md` - everyday Copilot/Codex workflow for JVM coding.
- `.github/copilot-instructions.md` - repo-level Copilot instructions.
- `scripts/sonar_export_rules.py` - export, import, normalize, summarize, and validate rules.
- `scripts/sonar_scan.sh` - portable Maven/Gradle/sonar-scanner wrapper.
- `scripts/sonar_pull_issues.py` - pull and filter Sonar issues.
- `scripts/sonar_verify_no_new_issues.py` - fail on new blocker/critical/major issues.
- `artifacts/` - atomic task evidence.
- `tasks/` - atomic task definitions.

## Quick Start

Use Python 3.11+ from the repository root.

Validate the committed active rules knowledge base:

```bash
python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

Run the test suite:

```bash
python3 -m unittest discover -s tests -v
```

Check the scanner wrapper syntax:

```bash
bash -n scripts/sonar_scan.sh
```

Inspect the committed public default metadata:

```bash
python3 -m json.tool .ai-governance/sonar/default-rules/metadata.json
```

Inspect the active sync report:

```bash
python3 -m json.tool .ai-governance/sonar/rules/evidence/sync-report.json
```

## Public Default Rules

Regenerate the active KB from the committed public default pack:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
```

Summarize and validate:

```bash
python3 scripts/sonar_export_rules.py summarize \
  --rules-dir .ai-governance/sonar/rules

python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

Refresh the committed public pack only from a traceable prepared JSON, XML, or CSV snapshot:

```bash
python3 scripts/sonar_export_rules.py import-public-snapshot \
  --input path/to/public-sonar-jvm-rules.json \
  --out-dir .ai-governance/sonar/default-rules \
  --languages java,kotlin,groovy,scala
```

Do not invent Sonar rule content or hand-author fake summaries.

## Internal SonarQube Rules

Set internal credentials in the shell. Do not put token values in commands, prompts, docs, or commits.

```bash
export SONAR_HOST_URL="https://sonarqube.company.internal"
export SONAR_TOKEN="replace-in-shell-only"
export SONAR_PROJECT_KEY="my-project-key"
```

Sync internal project active rules:

```bash
python3 scripts/sonar_export_rules.py export \
  --source internal \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules
```

Auto mode with fallback control:

```bash
python3 scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.example.json

python3 scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.example.json \
  --no-fallback
```

## Using With VS Code Copilot

Open the repository root in VS Code. Before asking Copilot to write or modify JVM code, make it read the local skill and the relevant language rules.

Prompt template:

```text
Use .skills/sonar-quality-guard/SKILL.md before coding.
Target language: Java.
Read only Java rules from .ai-governance/sonar/rules/normalized/active-rules.by-language.json
and the Java section of .ai-governance/sonar/rules/distilled/sonar-rules-summary.md.
Make the smallest behavior-preserving change.
Do not use NOSONAR.
After editing, list the exact tests and Sonar checks I should run.
```

For the full install-to-daily-use operator guide, read:

- `docs/vscode-copilot-sonar-guide.md`

## Issue Pull And No-New-Issues Check

Pull current issues:

```bash
python3 scripts/sonar_pull_issues.py \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --severities BLOCKER,CRITICAL,MAJOR \
  --languages java,kotlin,groovy,scala \
  --statuses OPEN,CONFIRMED,REOPENED \
  --out .ai-governance/sonar/issues/latest-issues.json \
  --markdown-out .ai-governance/sonar/issues/latest-issues.md
```

Fail on new blocker, critical, or major issues:

```bash
python3 scripts/sonar_verify_no_new_issues.py \
  --baseline .ai-governance/sonar/issues/baseline-issues.json \
  --latest .ai-governance/sonar/issues/latest-issues.json \
  --languages java,kotlin,groovy,scala
```

## Evidence Workflow

This repo uses atomic task evidence. Implementation and review work should record:

- `artifacts/<TASK-ID>/results.jsonl`
- `artifacts/<TASK-ID>/commands.jsonl`
- `artifacts/<TASK-ID>/git/diff.patch`
- `artifacts/<TASK-ID>/summary.md`
- command logs under `artifacts/<TASK-ID>/outputs/`

Validate task evidence with:

```bash
python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate <TASK-ID>
```

## Security

- Never commit real Sonar tokens.
- Never paste tokens into AI prompts.
- Use `--token-env SONAR_TOKEN`; do not pass token values as CLI arguments.
- Treat internal synced rule packs as potentially confidential.
- Public default rules may be committed.
- Internal rules should be committed only when repository policy allows it.

## Documentation

- `SonarSkillgoal.md` - original implementation goal and acceptance criteria.
- `docs/sonar-agent-governance.md` - architecture and governance model.
- `docs/vscode-copilot-sonar-guide.md` - detailed VS Code Copilot operator guide.
- `review.md` - latest structured implementation review.
- `MEMORY.md` - chronological decisions and evidence paths.

## Maintenance

After changing default rules, active rules, scripts, skills, or agents, run:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
bash -n scripts/sonar_scan.sh
```

After changing `.ai-governance/sonar/default-rules/**`, regenerate `.ai-governance/sonar/rules/**` and confirm default metadata counts match active sync-report counts.
