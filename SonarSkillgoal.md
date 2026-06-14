# Codex Development Prompt: Sonar Rules Skill & Agents for JVM Vibe Coding Governance

You are a senior platform engineer and AI coding-governance architect.

Build a production-ready local Sonar rules governance package for this repository. The package must allow Codex / VS Code Copilot to use Sonar rules during vibe coding, and must also support scanning existing code and safely fixing Sonar issues through an agent workflow.

## Primary Goal

Implement a local Sonar Rules Governance system with:

1. A rule export/sync script.

2. A local normalized rules knowledge base.

3. A Sonar Quality Guard skill.

4. A Sonar Rules Sync Agent.

5. A Sonar Remediation Agent.

6. A full VS Code Copilot usage guide.

7. Tests, examples, and evidence commands.

The solution must work for both:

- Public internet Sonar rules.

- Internal enterprise SonarQube rules.

The internal SonarQube URL, token, project key, and profile keys must all be parameterized. No internal URL, token, project key, or private rule content may be hardcoded.

## Additional Targets

### Target 1 — `sonar_export_rules.py` must support public and internal rules

Implement `scripts/sonar_export_rules.py`.

It must support two rule sources:

#### A. Public default rules

Public Sonar rules for JVM languages must be pre-downloaded and committed as the default local rule pack.

Required location:

```text
.ai-governance/sonar/default-rules/
  metadata.json
  public-jvm-rules.raw.json
  public-jvm-rules.normalized.json
  public-jvm-rules.summary.md
```

The default public rules pack must cover:

- Java

- Kotlin

- Groovy

- Scala

The public rules pack is the offline fallback. The script must be able to run without internal SonarQube access and still produce usable local rule summaries from this default pack.

Do not make normal development dependent on live public internet access.

Add a `refresh-public` command only as an optional operation, for example:

```bash
python scripts/sonar_export_rules.py refresh-public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/default-rules
```

If reliable public rule download is not possible from a stable machine-readable source, implement a documented importer that accepts a prepared JSON/XML/CSV snapshot and converts it into the normalized schema. In that case, provide:

```bash
python scripts/sonar_export_rules.py import-public-snapshot \
  --input path/to/public-sonar-jvm-rules.json \
  --out-dir .ai-governance/sonar/default-rules
```

#### B. Internal SonarQube rules

The script must support internal SonarQube via parameterized config and CLI arguments.

Example usage:

```bash
export SONAR_HOST_URL="https://sonarqube.company.internal"
export SONAR_TOKEN="***"
export SONAR_PROJECT_KEY="my-project"

python scripts/sonar_export_rules.py export \
  --source internal \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules
```

Also support config file mode:

```bash
python scripts/sonar_export_rules.py export \
  --config .ai-governance/sonar/config.json
```

Create example config:

```text
.ai-governance/sonar/config.example.json
```

Example schema:

```json
{
  "mode": "auto",
  "languages": ["java", "kotlin", "groovy", "scala"],
  "public_default_rules_dir": ".ai-governance/sonar/default-rules",
  "output_dir": ".ai-governance/sonar/rules",
  "internal": {
    "sonar_url_env": "SONAR_HOST_URL",
    "token_env": "SONAR_TOKEN",
    "project_key_env": "SONAR_PROJECT_KEY",
    "profile_keys": [],
    "allow_fallback_to_public_default": true
  },
  "language_key_overrides": {
    "java": "java",
    "kotlin": "kotlin",
    "groovy": "grvy",
    "scala": "scala"
  }
}
```

Implementation requirements:

- Use Python 3.11+.

- Prefer Python standard library unless a dependency is clearly justified.

- Use `argparse`.

- Use safe logging.

- Never print tokens.

- Never persist tokens.

- Implement pagination for Sonar Web API calls.

- Handle SSL/proxy/network errors clearly.

- Support `--source public`, `--source internal`, and `--source auto`.

- In `auto` mode:
  
  - use internal rules if internal config is complete and reachable;
  
  - otherwise fallback to public default rules if fallback is allowed.

- Write structured output:
  
  - raw rules
  
  - normalized rules
  
  - language-specific rules
  
  - severity-specific rules
  
  - distilled Markdown summaries
  
  - sync evidence metadata

Expected output structure:

```text
.ai-governance/sonar/rules/
  raw/
    internal.raw.json
    public-default.raw.json
  normalized/
    active-rules.json
    active-rules.by-language.json
    active-rules.by-severity.json
  distilled/
    sonar-rules-summary.md
    high-risk-rules.md
    sonar-fix-patterns.md
  evidence/
    sync-report.json
    sync-report.md
```

Normalized rule schema:

```json
{
  "source": {
    "source_type": "public-default|internal",
    "sonar_url": "redacted or public",
    "project_key": "optional",
    "profile_key": "optional",
    "language": "java",
    "synced_at": "ISO-8601 timestamp"
  },
  "rules": [
    {
      "key": "java:S112",
      "language": "java",
      "name": "Generic exceptions should never be thrown",
      "severity": "MAJOR",
      "type": "CODE_SMELL",
      "tags": [],
      "params": {},
      "active": true,
      "agent_summary": "Short, implementation-focused rule summary.",
      "bad_pattern": "What the agent should avoid.",
      "good_pattern": "What the agent should prefer.",
      "fix_strategy": "Safe minimal remediation strategy.",
      "false_positive_note": "When not to fix blindly.",
      "must_fix_for_new_code": true
    }
  ]
}
```

### Target 2 — Sonar Rules Sync Agent must support public and internal rules

Create:

```text
.agents/sonar-rules-sync-agent.md
```

The agent must support:

- public default rules

- internal SonarQube rules

- parameterized internal URL

- parameterized token

- parameterized project key

- optional profile keys

- JVM languages

- offline fallback

The agent must never assume that public rules are the source of truth when an internal SonarQube project profile is available.

The sync precedence must be:

```text
Internal project active rules > internal explicit profile rules > public default rules
```

The agent must generate an evidence report after sync:

```text
.ai-governance/sonar/rules/evidence/sync-report.md
```

Evidence must include:

- source type

- sync mode

- languages requested

- languages resolved

- rule counts by language

- rule counts by severity

- profile keys used if available

- fallback decision

- warnings

- timestamp

- commands run

The evidence must redact secrets.

### Target 3 — Support JVM languages: Java, Kotlin, Groovy, Scala

The whole solution must support JVM-family languages:

- Java

- Kotlin

- Groovy

- Scala

Implement language filtering across:

- export script

- normalized rule files

- distilled summaries

- skill

- sync agent

- remediation agent

- VS Code Copilot guide

- tests

Do not hardcode language keys in a way that cannot be overridden. Provide sensible defaults, but allow overrides in config because different SonarQube/plugin versions may expose language identifiers differently.

Required default language names:

```text
java
kotlin
groovy
scala
```

Required configurable Sonar language key mapping:

```json
{
  "java": "java",
  "kotlin": "kotlin",
  "groovy": "grvy",
  "scala": "scala"
}
```

If internal SonarQube API provides available languages, the script should prefer detected internal language keys over defaults, unless explicitly overridden.

### Target 4 — Skill and agents must support VS Code Copilot usage

Create a full VS Code Copilot guide:

```text
docs/vscode-copilot-sonar-guide.md
```

Also create or update:

```text
.github/copilot-instructions.md
```

The Copilot instructions must tell VS Code Copilot to:

1. Read the local Sonar Quality Guard skill before generating or modifying JVM code.

2. Read local Sonar distilled rules for the target language.

3. Prefer minimal, safe, semantic-preserving changes.

4. Avoid suppressing issues with `NOSONAR` unless explicitly approved.

5. Run or request verification commands after code generation.

6. Produce small patches instead of broad refactors.

7. Respect internal rule confidentiality.

The guide must include:

- Initial setup.

- How to refresh public default rules.

- How to sync internal SonarQube rules.

- How to configure environment variables.

- How to use with VS Code Copilot Chat.

- How to use with Agent mode.

- How to use with Codex CLI.

- How to scan existing code.

- How to ask Copilot to fix one Sonar rule group at a time.

- How to verify no new Sonar issues.

- How to handle internal rules safely.

- Example prompts for Java, Kotlin, Groovy, and Scala.

- Troubleshooting.

Include example VS Code Copilot prompts such as:

```text
Use the Sonar Quality Guard skill. I am modifying Java files under src/main/java.
Read .ai-governance/sonar/rules/distilled/sonar-rules-summary.md and apply only Java rules.
Make the smallest safe change. Do not use NOSONAR. After editing, tell me which verification commands to run.
```

```text
Use the Sonar Remediation Agent workflow. Fix only rule java:S112 in the selected file.
Do not refactor unrelated code. Preserve behavior. Run tests or provide the exact test commands.
```

```text
Use the Sonar Rules Sync Agent workflow. Sync internal SonarQube rules using SONAR_HOST_URL, SONAR_TOKEN, and SONAR_PROJECT_KEY.
Support java,kotlin,groovy,scala. If internal access fails, fallback to the committed public default rules and record the fallback reason.
```

## Required Files to Create

Create or update the following files:

```text
scripts/sonar_export_rules.py
scripts/sonar_scan.sh
scripts/sonar_pull_issues.py
scripts/sonar_verify_no_new_issues.py

.ai-governance/sonar/config.example.json
.ai-governance/sonar/default-rules/metadata.json
.ai-governance/sonar/default-rules/public-jvm-rules.raw.json
.ai-governance/sonar/default-rules/public-jvm-rules.normalized.json
.ai-governance/sonar/default-rules/public-jvm-rules.summary.md

.skills/sonar-quality-guard/SKILL.md

.agents/sonar-rules-sync-agent.md
.agents/sonar-remediation-agent.md
.agents/sonar-vibe-coding-agent.md

.github/copilot-instructions.md
docs/vscode-copilot-sonar-guide.md
docs/sonar-agent-governance.md

tests/test_sonar_export_rules.py
tests/fixtures/sonar/internal_qualityprofiles_search.json
tests/fixtures/sonar/internal_rules_search_java.json
tests/fixtures/sonar/public_jvm_rules_snapshot.json
```

If this repository uses a different tests folder convention, adapt to the existing structure but keep the same test coverage.

## Sonar Quality Guard Skill Requirements

Create:

```text
.skills/sonar-quality-guard/SKILL.md
```

The skill must include:

1. Purpose.

2. When to use.

3. Source of truth.

4. Public vs internal rules precedence.

5. JVM language scope.

6. Mandatory workflow.

7. Pre-generation checklist.

8. Post-generation checklist.

9. Rules for scanning existing code.

10. Rules for safe remediation.

11. Anti-patterns.

12. Completion criteria.

Mandatory skill behavior:

- Always identify target language before coding.

- Load only relevant language rules.

- Prefer internal rules if available.

- Fallback to public default rules only when internal rules are missing or unavailable.

- Do not overfit to rule text while breaking business behavior.

- Do not use `NOSONAR` by default.

- Do not make broad unrelated refactors.

- Always recommend verification commands.

- For existing code remediation, fix one rule group or one small file group per iteration.

## Sonar Remediation Agent Requirements

Create:

```text
.agents/sonar-remediation-agent.md
```

The remediation agent must follow this workflow:

1. Establish baseline:
   
   - build
   
   - tests
   
   - current Sonar issues if available

2. Group issues by:
   
   - language
   
   - severity
   
   - rule key
   
   - file
   
   - fix risk

3. Select a small remediation batch.

4. Read the exact local rule summary.

5. Apply the smallest semantic-preserving patch.

6. Run formatter/build/tests.

7. Re-run Sonar verification or issue pull.

8. Produce before/after evidence.

9. Stop if behavior, tests, or build regress.

10. Never hide issues with broad suppressions.

The agent must explicitly separate:

- safe automatic fixes

- risky fixes requiring human review

- likely false positives

- issues requiring design refactoring

## Script Requirements

### `scripts/sonar_export_rules.py`

Required subcommands:

```bash
python scripts/sonar_export_rules.py export
python scripts/sonar_export_rules.py refresh-public
python scripts/sonar_export_rules.py import-public-snapshot
python scripts/sonar_export_rules.py summarize
python scripts/sonar_export_rules.py validate
```

Required flags:

```text
--source public|internal|auto
--sonar-url
--token-env
--project-key
--profile-key
--languages
--config
--out-dir
--default-rules-dir
--allow-fallback
--no-fallback
--log-level
```

### `scripts/sonar_scan.sh`

Implement a portable wrapper that runs local Sonar analysis when scanner configuration is available.

It should support common JVM build tools:

- Maven

- Gradle

- plain `sonar-scanner`

It must not require a specific build tool to exist.

### `scripts/sonar_pull_issues.py`

Pull issues from internal SonarQube when configured.

Support:

- project key

- severity filtering

- language filtering

- issue status filtering

- output JSON

- output Markdown summary

### `scripts/sonar_verify_no_new_issues.py`

Compare baseline and latest issues.

Support:

- no new blocker issues

- no new critical issues

- no new major issues

- optional language filter

- optional new-code-only mode if Sonar data supports it

## Security Requirements

- Never commit tokens.

- Never print tokens.

- Never write internal URLs into public example files except placeholders.

- Redact secrets in logs and evidence.

- Internal rules may be confidential; treat them as repo-local governance data.

- Do not send internal rules to external services.

- The public default rule pack may be committed.

- Internal synced rule packs should be controlled by repository policy. Add a note explaining when to commit or not commit them.

## Testing Requirements

Add unit tests for:

1. Public default rules load successfully.

2. Internal API fixture rules normalize correctly.

3. Auto mode falls back to public default when internal config is missing.

4. Auto mode uses internal rules when internal config is complete.

5. Language filtering works for Java, Kotlin, Groovy, Scala.

6. Language key overrides work.

7. Token redaction works.

8. Pagination is handled.

9. Distilled Markdown summaries are generated.

10. Validation fails clearly when no usable rules exist.

Tests must not require live SonarQube access.

Use fixtures under:

```text
tests/fixtures/sonar/
```

## Documentation Requirements

Create:

```text
docs/sonar-agent-governance.md
docs/vscode-copilot-sonar-guide.md
```

The governance document must explain:

- architecture

- public vs internal rules

- precedence model

- local rule pack format

- skill usage

- agent usage

- CI integration

- security considerations

- evidence model

- known limitations

The VS Code Copilot guide must be practical and step-by-step.

It must include command examples for:

```bash
# Use committed public default rules
python scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala

# Use internal SonarQube rules
export SONAR_HOST_URL="https://sonarqube.company.internal"
export SONAR_TOKEN="***"
export SONAR_PROJECT_KEY="my-project"

python scripts/sonar_export_rules.py export \
  --source internal \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --languages java,kotlin,groovy,scala

# Auto mode
python scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.json

# Validate local rules
python scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules

# Pull issues
python scripts/sonar_pull_issues.py \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --languages java,kotlin,groovy,scala \
  --out .ai-governance/sonar/issues/latest-issues.json
```

## Completion Criteria

The task is complete only when:

1. All required files are created or updated.

2. `sonar_export_rules.py` works in public default mode without internal SonarQube.

3. `sonar_export_rules.py` works in internal mode using parameterized URL/token/project key.

4. Auto mode works with fallback.

5. JVM language filtering works for Java, Kotlin, Groovy, Scala.

6. The Sonar Rules Sync Agent supports public and internal rules.

7. The Sonar Quality Guard skill is complete.

8. The Sonar Remediation Agent is complete.

9. VS Code Copilot instructions and guide are complete.

10. Tests pass.

11. No secrets are hardcoded.

12. Evidence is produced.

## Evidence to Produce

Create:

```text
.ai-governance/sonar/evidence/implementation-report.md
```

Include:

- files created

- commands run

- tests run

- sample public export output

- sample internal fixture normalization output

- rule counts by language

- rule counts by severity

- known limitations

- next recommended CI integration steps

## Development Discipline

Use an atomic implementation approach:

1. Inspect repository structure first.

2. Do not overwrite existing governance files blindly.

3. Create minimal cohesive patches.

4. Keep scripts deterministic.

5. Keep docs actionable.

6. Run tests.

7. Provide final evidence.

Do not stop at documentation. Implement the scripts, skill, agents, Copilot guide, tests, and evidence.
