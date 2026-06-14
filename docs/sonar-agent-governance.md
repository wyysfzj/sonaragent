# Sonar Agent Governance

## Architecture

This repository contains a local Sonar JVM governance package for AI-assisted coding. It keeps rules, summaries, skills, agents, issue snapshots, and evidence in the repository so Codex and VS Code Copilot can use Sonar guidance without depending on live public internet access.

Core pieces:

- `scripts/sonar_export_rules.py`: exports, imports, normalizes, summarizes, and validates rules.
- `.ai-governance/sonar/default-rules/`: committed public JVM fallback pack.
- `.ai-governance/sonar/rules/`: generated active rule pack from public, internal, or auto sync.
- `.skills/sonar-quality-guard/SKILL.md`: coding workflow for Sonar-aware JVM work.
- `.agents/sonar-*.md`: sync, remediation, and vibe coding workflows.
- `scripts/sonar_pull_issues.py`: pulls issues from internal SonarQube or fixtures.
- `scripts/sonar_verify_no_new_issues.py`: compares issue snapshots.
- `scripts/sonar_scan.sh`: portable local scanner wrapper.

## Public Versus Internal Rules

Public defaults provide an offline-usable JVM Sonar rules pack for Java, Kotlin, Groovy, and Scala. The committed default pack is imported from the public SonarCloud rules API under `organization=sonarsource` and currently contains 1041 traceable rules:

- Java: 763
- Kotlin: 175
- Groovy: 62
- Scala: 41

Normal development does not require live public internet access after the pack is committed. To refresh the committed public pack, import a prepared, traceable snapshot with `scripts/sonar_export_rules.py import-public-snapshot`.

Supported prepared snapshot formats are JSON, XML, and CSV. The importer converts those snapshots into the normalized schema and regenerated summaries.

Internal SonarQube rules are preferred when configured because they reflect the enterprise project profile.

Precedence:

```text
Internal project active rules > internal explicit profile rules > public default rules
```

## Local Rule Pack Format

Generated rules use:

```text
.ai-governance/sonar/rules/
  raw/
  normalized/
  distilled/
  evidence/
```

The normalized schema stores source metadata and rule records with key, language, name, severity, type, tags, params, active status, agent summary, bad pattern, good pattern, fix strategy, false-positive note, and new-code fix guidance.

## Skill Usage

Use `.skills/sonar-quality-guard/SKILL.md` before JVM code generation, review, or remediation. The skill requires identifying the target language, loading relevant local rules, preferring internal rules, avoiding default suppressions, and recommending verification.

## Agent Usage

- `.agents/sonar-rules-sync-agent.md`: keeps local rules current.
- `.agents/sonar-remediation-agent.md`: fixes existing issues in small batches.
- `.agents/sonar-vibe-coding-agent.md`: guides everyday AI coding with Sonar rules loaded first.

## CI Integration

Recommended CI steps:

1. Export or validate committed rules.
2. Run the project build and tests.
3. Run `scripts/sonar_scan.sh` when scanner configuration exists.
4. Pull latest issues with `scripts/sonar_pull_issues.py`.
5. Compare baseline and latest with `scripts/sonar_verify_no_new_issues.py`.

## Security Considerations

- Never commit tokens.
- Never print tokens.
- Use placeholder URLs in examples.
- Treat internal rule packs as repo-local governance data.
- Commit internal synced rules only when repository policy permits it.
- Do not send internal rules to external services.

## Evidence Model

Rule sync writes `.ai-governance/sonar/rules/evidence/sync-report.json` and `.ai-governance/sonar/rules/evidence/sync-report.md`.

Implementation evidence for this package is written to `.ai-governance/sonar/evidence/implementation-report.md` and `artifacts/SONAR-GOV-001/`.

## Known Limitations

- Live public rule downloading remains outside the normal development path. Use `import-public-snapshot` with a prepared JSON, XML, or CSV public snapshot to refresh the committed public pack.
- The committed public default pack reflects the public SonarCloud rule metadata captured in `.ai-governance/sonar/default-rules/metadata.json`; refresh it when the project needs a newer public snapshot.
- Internal SonarQube API behavior can differ by version and plugin. Use language key overrides in config when needed.
- The scan wrapper delegates to configured Maven, Gradle, or `sonar-scanner`; it does not install scanners.
