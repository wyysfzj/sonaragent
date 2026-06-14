# SONAR-GOV-001: Local Sonar Rules Governance Package

## Source Prompt

- `SonarSkillgoal.md`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: low
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Build the local Sonar JVM rules governance package requested in `SonarSkillgoal.md`: scripts, default public rules pack, normalized rule generation, internal SonarQube sync support, skill, agents, VS Code Copilot guide, governance documentation, tests, and implementation evidence.

The closed behavior is:

- Public default export works offline for Java, Kotlin, Groovy, and Scala from committed local rule data.
- Internal export works from parameterized SonarQube URL, token environment variable, project key, profile keys, language filters, and language key overrides.
- Auto mode uses internal rules when internal config is complete and reachable, otherwise falls back to public default rules when fallback is allowed.
- Rule normalization, language filtering, severity grouping, Markdown summaries, sync reports, and validation are deterministic and token-safe.
- Scan, issue pull, and no-new-issue verification helpers exist and are documented.
- Sonar Quality Guard, Sonar Rules Sync Agent, Sonar Remediation Agent, Sonar Vibe Coding Agent, Copilot instructions, VS Code guide, governance docs, tests, and evidence report exist.

## Explicit Non-Closure

- Do not add a real internal SonarQube URL, token, project key, profile key, or private rule content.
- Do not require live public internet access for normal development or tests.
- Do not add non-standard Python runtime dependencies.
- Do not integrate this package into a CI provider pipeline.
- Do not run a live internal SonarQube scan.

## Remaining Follow-Up Task IDs

None

## Allowed Files

- `AGENTS.md`
- `SonarSkillgoal.md`
- `tasks/SONAR-GOV-001.md`
- `docs/superpowers/plans/2026-06-14-sonar-governance.md`
- `scripts/sonar_export_rules.py`
- `scripts/sonar_scan.sh`
- `scripts/sonar_pull_issues.py`
- `scripts/sonar_verify_no_new_issues.py`
- `.ai-governance/`
- `.ai-governance/sonar/**`
- `.skills/`
- `.skills/sonar-quality-guard/SKILL.md`
- `.agents/`
- `.agents/sonar-rules-sync-agent.md`
- `.agents/sonar-remediation-agent.md`
- `.agents/sonar-vibe-coding-agent.md`
- `.github/`
- `.github/copilot-instructions.md`
- `docs/vscode-copilot-sonar-guide.md`
- `docs/sonar-agent-governance.md`
- `tests/test_sonar_export_rules.py`
- `tests/fixtures/sonar/**`
- `artifacts/SONAR-GOV-001/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/SONAR-GOV-001.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir .ai-governance/sonar/rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules`
- `python3 scripts/sonar_export_rules.py import-public-snapshot --input tests/fixtures/sonar/public_jvm_rules_snapshot.json --out-dir /tmp/sonar-public-import`
- `python3 scripts/sonar_export_rules.py summarize --rules-dir .ai-governance/sonar/rules`
- `python3 scripts/sonar_pull_issues.py --from-file tests/fixtures/sonar/internal_issues_search.json --out /tmp/sonar-issues.json --markdown-out /tmp/sonar-issues.md --languages java,kotlin`
- `python3 scripts/sonar_verify_no_new_issues.py --baseline tests/fixtures/sonar/baseline_issues.json --latest tests/fixtures/sonar/latest_issues.json --fail-on BLOCKER,CRITICAL,MAJOR`
- `bash -n scripts/sonar_scan.sh`

## Evidence Path

- `artifacts/SONAR-GOV-001/`
- `.ai-governance/sonar/evidence/implementation-report.md`
