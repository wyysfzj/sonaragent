# VS Code Copilot Sonar Guide

This guide is the operator path for using VS Code Copilot with the local Sonar governance package in this repository. It starts at a clean workstation setup and ends with daily rule-aware code generation, review, issue pulling, and verification.

Use it when you want Copilot Chat or Agent mode to generate, modify, or review Java, Kotlin, Groovy, or Scala code while respecting the committed Sonar rules knowledge base.

## 1. Overview

The governance package solves a common failure mode: an AI assistant writes plausible JVM code but does not know the project Sonar rules that will later block the change. The repo keeps a local normalized Sonar rules knowledge base so an agent can read rules before coding.

There are two rule sources:

- Public default rules: the committed traceable public SonarCloud JVM rule pack under `.ai-governance/sonar/default-rules/`. Normal development can use this without live public internet access.
- Internal SonarQube rules: active rules pulled from your organization SonarQube instance using environment-provided URL, token, project key, and optional profile keys.

Precedence is strict:

```text
Internal project active rules > internal explicit profile rules > public default rules
```

Current committed state:

- Public default pack: 1041 rules from the SonarCloud public rules API.
- Active local KB: 1041 public-default rules generated from the committed default pack.
- Language counts: Java 763, Kotlin 175, Groovy 62, Scala 41.
- Severity counts: BLOCKER 75, CRITICAL 196, MAJOR 491, MINOR 260, INFO 19.
- Public pack retrieval date recorded in metadata: 2026-06-14.

The most important local files are:

- `.github/copilot-instructions.md`: repo-level Copilot behavior.
- `.skills/sonar-quality-guard/SKILL.md`: local Sonar guard skill Copilot/agents should read before JVM code work.
- `.ai-governance/sonar/default-rules/metadata.json`: provenance and counts for the committed public default pack.
- `.ai-governance/sonar/rules/normalized/active-rules.json`: active normalized rules.
- `.ai-governance/sonar/rules/normalized/active-rules.by-language.json`: active rules grouped by canonical language.
- `.ai-governance/sonar/rules/distilled/sonar-rules-summary.md`: human-readable rule summaries for agents.
- `.ai-governance/sonar/rules/evidence/sync-report.json`: latest active KB sync evidence.
- `.ai-governance/sonar/rules/evidence/sync-report.md`: readable sync evidence.

## 2. Prerequisites

Install or verify the required tools before opening VS Code for rule-aware work.

Required:

- VS Code.
- Git.
- Python 3.11 or newer.
- Bash or zsh shell.
- VS Code GitHub Copilot extension.
- VS Code GitHub Copilot Chat extension, or the combined Copilot extension if your VS Code distribution bundles chat.

Recommended:

- Codex CLI, if you also want terminal agent workflows.
- Maven or `./mvnw` for Maven JVM projects.
- Gradle or `./gradlew` for Gradle JVM projects.
- `sonar-scanner` for projects that do not expose Maven or Gradle Sonar tasks.

Optional for internal SonarQube:

- Network access to the internal SonarQube host.
- A SonarQube token with permission to read project quality profiles, active rules, and issues.
- The internal SonarQube project key.

Check local tools:

```bash
git --version
python3 --version
bash --version
zsh --version
code --version
```

Python must report 3.11 or newer. The scripts are stdlib-only and do not require `pip install`.

## 3. Repository Setup Checks

Run these checks from the repository root.

Verify required files exist:

```bash
test -f .github/copilot-instructions.md
test -f .skills/sonar-quality-guard/SKILL.md
test -f .ai-governance/sonar/default-rules/metadata.json
test -f .ai-governance/sonar/rules/normalized/active-rules.json
test -f .ai-governance/sonar/rules/evidence/sync-report.json
test -f scripts/sonar_export_rules.py
test -f scripts/sonar_scan.sh
test -f scripts/sonar_pull_issues.py
test -f scripts/sonar_verify_no_new_issues.py
```

Inspect the committed public default pack metadata:

```bash
python3 -m json.tool .ai-governance/sonar/default-rules/metadata.json
```

Expected current values:

- `rule_count`: `1041`
- `counts_by_language.java`: `763`
- `counts_by_language.kotlin`: `175`
- `counts_by_language.groovy`: `62`
- `counts_by_language.scala`: `41`
- `normal_development_requires_public_internet`: `false`
- provenance text states this is the committed public default pack, not a demo seed.

Validate the committed active KB:

```bash
python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

Expected output:

```text
Sonar rules validation PASS
```

Confirm active KB counts:

```bash
python3 -m json.tool .ai-governance/sonar/rules/evidence/sync-report.json
```

Expected current values:

- `source_type`: `public-default`
- `sync_mode`: `public`
- `fallback.used`: `false`
- `rule_counts_by_language`: Groovy 62, Java 763, Kotlin 175, Scala 41.
- `rule_counts_by_severity`: BLOCKER 75, CRITICAL 196, INFO 19, MAJOR 491, MINOR 260.

## 4. First-Time Public Default Setup

Use the public default path when you do not have internal SonarQube access or when you need a deterministic local baseline. Normal development does not require live public internet because the public pack is committed.

Regenerate the active KB from the committed public default pack:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
```

Validate the generated active KB:

```bash
python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

Regenerate distilled summaries if active rules were edited or exported:

```bash
python3 scripts/sonar_export_rules.py summarize \
  --rules-dir .ai-governance/sonar/rules
```

Files written by export:

- `.ai-governance/sonar/rules/raw/public-default.raw.json`
- `.ai-governance/sonar/rules/normalized/active-rules.json`
- `.ai-governance/sonar/rules/normalized/active-rules.by-language.json`
- `.ai-governance/sonar/rules/normalized/active-rules.by-severity.json`
- `.ai-governance/sonar/rules/distilled/sonar-rules-summary.md`
- `.ai-governance/sonar/rules/distilled/high-risk-rules.md`
- `.ai-governance/sonar/rules/distilled/sonar-fix-patterns.md`
- `.ai-governance/sonar/rules/evidence/sync-report.json`
- `.ai-governance/sonar/rules/evidence/sync-report.md`

## 5. Internal SonarQube Setup

Use internal SonarQube when repository policy says internal project rules are authoritative.

Set environment variables:

```bash
export SONAR_HOST_URL="https://sonarqube.company.internal"
export SONAR_TOKEN="replace-with-token-in-your-shell-only"
export SONAR_PROJECT_KEY="my-project-key"
```

Do not paste the real token into prompts, docs, commits, shell history examples, or screenshots. The scripts take the token environment variable name through `--token-env`; they do not require the token value on the command line.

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

Sync internal rules with explicit profile fallback:

```bash
python3 scripts/sonar_export_rules.py export \
  --source internal \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --profile-key "java-profile-key" \
  --profile-key "kotlin-profile-key" \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules
```

When the project profile lookup succeeds, project active rules win over explicit profile keys. Explicit profile keys are used when project profiles are unavailable or when no project key is provided.

Use auto mode with the sample config pattern:

```bash
cp .ai-governance/sonar/config.example.json .ai-governance/sonar/config.local.json
python3 scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.local.json
```

The sample config uses environment variable names:

- `SONAR_HOST_URL`
- `SONAR_TOKEN`
- `SONAR_PROJECT_KEY`

Auto mode behavior:

- If internal config is complete, it attempts internal export first.
- If internal export fails and fallback is allowed, it exports from the committed public default pack and records the fallback reason.
- If internal config is incomplete and fallback is allowed, it exports public default rules and records the fallback reason.
- If `--no-fallback` is used, auto mode fails instead of silently using public defaults.

Disable fallback:

```bash
python3 scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.local.json \
  --no-fallback
```

Language key behavior:

- Canonical local language names are `java`, `kotlin`, `groovy`, and `scala`.
- Default Sonar API keys are `java`, `kotlin`, `grvy`, and `scala`.
- Internal export asks the SonarQube `/api/languages/list` endpoint when available.
- Explicit config overrides remain highest priority. Use them when an internal server uses a nonstandard key.

Example override in `.ai-governance/sonar/config.local.json`:

```json
{
  "language_key_overrides": {
    "groovy": "grvy"
  }
}
```

## 6. VS Code Copilot Setup

Open the repository root in VS Code. Copilot must see the repo files, not an isolated subdirectory.

Check repo instructions:

```bash
test -f .github/copilot-instructions.md
```

The instructions tell Copilot to:

- Read `.skills/sonar-quality-guard/SKILL.md` before JVM code generation, modification, or review.
- Load relevant local rules from `.ai-governance/sonar/rules/**`.
- Prefer internal synced rules when present and authoritative.
- Avoid `NOSONAR` and broad behavior-changing refactors.
- Keep patches small and run verification.

In Copilot Chat, explicitly name the local skill and target language:

```text
Before editing, read .skills/sonar-quality-guard/SKILL.md.
Then read only the Java section of .ai-governance/sonar/rules/distilled/sonar-rules-summary.md
and the java entry in .ai-governance/sonar/rules/normalized/active-rules.by-language.json.
Modify only the selected Java file.
```

To make Copilot read only relevant JVM language rules:

- State the exact language in the prompt.
- Point to `active-rules.by-language.json` and name the key: `java`, `kotlin`, `groovy`, or `scala`.
- For readable context, point to the matching language heading in `distilled/sonar-rules-summary.md`.
- Ask Copilot to ignore other languages unless a cross-language build file is directly in scope.

Agent mode workflow:

1. Open Copilot Chat.
2. Select Agent mode.
3. Paste a task prompt that names the local skill, target files, target language, allowed scope, and verification command.
4. Require Copilot to explain which rules it applied before accepting edits.
5. Review the diff manually.
6. Run the relevant tests and Sonar validation commands yourself.

Agent mode prompt skeleton:

```text
Use .skills/sonar-quality-guard/SKILL.md before coding.
Target language: Java.
Target files: src/main/java/path/Example.java.
Read only Java rules from .ai-governance/sonar/rules/normalized/active-rules.by-language.json
and the Java section of .ai-governance/sonar/rules/distilled/sonar-rules-summary.md.
Make the smallest behavior-preserving change.
Do not use NOSONAR.
After editing, list the exact tests and Sonar checks I should run.
```

## 7. Daily Usage Workflows

### Generate New Java/Kotlin/Groovy/Scala Code

Before generation:

```bash
python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

Prompt Copilot with:

- Target language.
- Target file or package.
- Relevant local rule file.
- Behavior and API constraints.
- Verification command.

After generation:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
```

Run project-specific JVM tests as applicable.

### Modify Existing JVM Code

Use a narrow prompt:

```text
Use .skills/sonar-quality-guard/SKILL.md.
I am modifying only src/main/java/path/Example.java.
Read Java rules from the local active KB.
Preserve behavior and public API.
Do not refactor unrelated code.
Do not use NOSONAR.
```

### Review A Patch For Sonar Risks

Use review-only mode before accepting edits:

```text
Review this patch only. Do not edit files.
Use .skills/sonar-quality-guard/SKILL.md and the relevant local active rules.
Report potential Sonar violations by rule key, file, line, risk, and smallest safe fix.
Separate must-fix issues from optional cleanup.
```

### Sync Rules Before Work

Public default sync:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
```

Internal sync:

```bash
python3 scripts/sonar_export_rules.py export \
  --source internal \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules
```

Always validate after sync:

```bash
python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

### Fix One Sonar Rule Group

Use one rule key and one file group at a time:

```text
Use the Sonar Remediation Agent workflow.
Fix only rule java:S112 in src/main/java/path/Example.java.
Read the exact rule summary from the local active KB first.
Preserve behavior.
Do not change unrelated files.
Do not use NOSONAR.
After editing, list the exact verification commands.
```

### Pull Issues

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

If your SonarQube instance uses a nonstandard language key, add overrides:

```bash
python3 scripts/sonar_pull_issues.py \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --severities BLOCKER,CRITICAL,MAJOR \
  --languages groovy \
  --language-key-overrides groovy=grvy \
  --out .ai-governance/sonar/issues/latest-groovy-issues.json
```

### Verify No New Blocker/Critical/Major Issues

The default fail-on set is `BLOCKER,CRITICAL,MAJOR`.

```bash
python3 scripts/sonar_verify_no_new_issues.py \
  --baseline .ai-governance/sonar/issues/baseline-issues.json \
  --latest .ai-governance/sonar/issues/latest-issues.json \
  --languages java,kotlin,groovy,scala
```

Use `--new-code-only` when your issue snapshots include Sonar new-code markers and you want to ignore pre-existing non-new issues:

```bash
python3 scripts/sonar_verify_no_new_issues.py \
  --baseline .ai-governance/sonar/issues/baseline-issues.json \
  --latest .ai-governance/sonar/issues/latest-issues.json \
  --fail-on BLOCKER,CRITICAL,MAJOR \
  --languages java,kotlin,groovy,scala \
  --new-code-only
```

## 8. Prompt Library

### Java Generation

```text
Use .skills/sonar-quality-guard/SKILL.md before coding.
Generate Java code only for [file/package].
Read Java rules from .ai-governance/sonar/rules/normalized/active-rules.by-language.json
and the Java section of .ai-governance/sonar/rules/distilled/sonar-rules-summary.md.
Preserve the existing architecture and public API.
Avoid Sonar blocker, critical, and major violations.
Do not use NOSONAR.
After editing, list the exact build/test/Sonar commands to run.
```

### Kotlin Generation

```text
Use .skills/sonar-quality-guard/SKILL.md before coding.
Generate Kotlin code only for [file/package].
Read Kotlin rules from the local active KB.
Preserve null-safety intent, coroutine semantics, and public API.
Avoid broad rewrites and do not use NOSONAR.
After editing, list the exact verification commands.
```

### Groovy Generation

```text
Use .skills/sonar-quality-guard/SKILL.md before coding.
Generate Groovy code only for [file/package].
Read Groovy rules from the local active KB and respect the configured Sonar language key mapping.
Keep dynamic behavior intentional and covered by tests.
Do not use NOSONAR.
After editing, list the exact verification commands.
```

### Scala Generation

```text
Use .skills/sonar-quality-guard/SKILL.md before coding.
Generate Scala code only for [file/package].
Read Scala rules from the local active KB.
Preserve type signatures, effect boundaries, and behavior.
Do not use NOSONAR.
After editing, list the exact verification commands.
```

### Internal Sonar Sync

```text
Use the Sonar Rules Sync Agent workflow.
Sync internal SonarQube rules using SONAR_HOST_URL, SONAR_TOKEN, and SONAR_PROJECT_KEY.
Use Java, Kotlin, Groovy, and Scala.
Preserve the precedence: internal project active rules > internal explicit profile rules > public default rules.
Validate .ai-governance/sonar/rules after sync and summarize fallback or warnings.
```

### Public Fallback Sync

```text
Use the Sonar Rules Sync Agent workflow.
Export public default rules from .ai-governance/sonar/default-rules to .ai-governance/sonar/rules.
Do not use live public internet.
Validate the active KB and confirm 1041 rules across Java, Kotlin, Groovy, and Scala.
```

### One-Rule Remediation

```text
Use the Sonar Remediation Agent workflow.
Fix only rule [rule-key] in [file].
Read the exact rule entry from the local active KB before editing.
Make the smallest behavior-preserving change.
Do not modify unrelated files.
Do not use NOSONAR.
Run or list the exact verification commands.
```

### One-File Remediation

```text
Use .skills/sonar-quality-guard/SKILL.md.
Review and remediate only [file].
Use only [language] rules from the local active KB.
Prioritize blocker, critical, and major issues.
Preserve behavior and do not use NOSONAR.
Stop after this file and report remaining issues separately.
```

### Review-Only Mode

```text
Review only. Do not edit files.
Use .skills/sonar-quality-guard/SKILL.md and the relevant local active KB.
List likely Sonar issues by rule key, severity, file, and smallest safe fix.
Mark any uncertain item as needs verification.
```

### No-New-Issues Verification

```text
Use the local Sonar issue verification workflow.
Compare the baseline and latest issue snapshots.
Fail on new BLOCKER, CRITICAL, or MAJOR issues.
Report each new issue with rule, language, severity, component, and line.
Do not change code.
```

### Troubleshooting Language Key Mismatch

```text
Diagnose a Sonar language key mismatch.
Compare the requested canonical language [java|kotlin|groovy|scala] with the Sonar API key.
Check .ai-governance/sonar/config.example.json language_key_overrides.
Suggest the smallest explicit override and the command to rerun.
Do not change unrelated config.
```

## 9. Command Reference

### `sonar_export_rules.py export`

Public default export:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
```

Internal export:

```bash
python3 scripts/sonar_export_rules.py export \
  --source internal \
  --sonar-url "$SONAR_HOST_URL" \
  --token-env SONAR_TOKEN \
  --project-key "$SONAR_PROJECT_KEY" \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules
```

Auto export with no fallback:

```bash
python3 scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.local.json \
  --no-fallback
```

### `refresh-public`

Refresh public default outputs from an existing committed or prepared raw snapshot:

```bash
python3 scripts/sonar_export_rules.py refresh-public \
  --input path/to/public-jvm-rules.raw.json \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/default-rules
```

If `--input` is omitted, the command uses `.ai-governance/sonar/default-rules/public-jvm-rules.raw.json`. Live public download is intentionally not implemented in this command.

### `import-public-snapshot`

Import a prepared JSON, XML, or CSV snapshot:

```bash
python3 scripts/sonar_export_rules.py import-public-snapshot \
  --input path/to/public-sonar-jvm-rules.json \
  --out-dir .ai-governance/sonar/default-rules \
  --languages java,kotlin,groovy,scala
```

Use the same command for `.xml` or `.csv` input. After updating default rules, regenerate `.ai-governance/sonar/rules/**` with `export --source public` and validate.

### `summarize`

```bash
python3 scripts/sonar_export_rules.py summarize \
  --rules-dir .ai-governance/sonar/rules
```

This regenerates:

- `distilled/sonar-rules-summary.md`
- `distilled/high-risk-rules.md`
- `distilled/sonar-fix-patterns.md`

### `validate`

```bash
python3 scripts/sonar_export_rules.py validate \
  --rules-dir .ai-governance/sonar/rules
```

Validation checks required generated files, normalized rule schema, by-language consistency, by-severity consistency, distilled summaries, and sync-report counts.

### `sonar_scan.sh`

```bash
bash scripts/sonar_scan.sh
```

The wrapper chooses the first available scanner path:

1. Executable `./mvnw`.
2. Maven project with installed `mvn`.
3. Executable `./gradlew`.
4. Gradle project with installed `gradle`.
5. Installed `sonar-scanner`.

Pass scanner-specific arguments after the script name:

```bash
bash scripts/sonar_scan.sh -Dsonar.projectKey="$SONAR_PROJECT_KEY"
```

### `sonar_pull_issues.py`

Live pull:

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

Fixture/local file mode:

```bash
python3 scripts/sonar_pull_issues.py \
  --from-file path/to/issues-fixture.json \
  --severities BLOCKER,CRITICAL,MAJOR \
  --languages java,kotlin,groovy,scala \
  --out /tmp/filtered-sonar-issues.json
```

### `sonar_verify_no_new_issues.py`

```bash
python3 scripts/sonar_verify_no_new_issues.py \
  --baseline .ai-governance/sonar/issues/baseline-issues.json \
  --latest .ai-governance/sonar/issues/latest-issues.json \
  --fail-on BLOCKER,CRITICAL,MAJOR \
  --languages java,kotlin,groovy,scala
```

If matching new issues are found, the command exits nonzero and prints each issue to stderr.

## 10. Troubleshooting

### Python Version Too Old

Symptom: commands fail with syntax or typing errors.

Check:

```bash
python3 --version
```

Fix: install Python 3.11 or newer and rerun the command.

### Missing Active Rules

Symptom: `validate` reports missing `active-rules.json` or no usable rules.

Fix:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
```

### Active KB Stale Vs Default Pack

Symptom: metadata shows 1041 rules but `sync-report.json` or `active-rules.json` shows different counts.

Fix:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
```

Then inspect:

```bash
python3 -m json.tool .ai-governance/sonar/rules/evidence/sync-report.json
```

### Missing Internal Config

Symptom: internal export fails because URL, token, project key, or profile keys are missing.

Fix: set `SONAR_HOST_URL`, `SONAR_TOKEN`, and `SONAR_PROJECT_KEY`, or use `--source public`.

### Token Env Var Missing

Symptom: live internal commands say a token is required.

Check:

```bash
test -n "$SONAR_TOKEN"
```

Fix: export the token in your shell. Do not put the token value in the command.

### Internal API Unavailable

Symptom: HTTP, connection, or TLS errors from SonarQube API.

Fix:

- Confirm VPN/network access.
- Confirm `SONAR_HOST_URL` is reachable.
- Confirm token permissions.
- Use `--source auto` only if public fallback is acceptable.
- Use `--no-fallback` when internal rules are mandatory and public fallback would be unsafe.

### Wrong Groovy Language Key

Symptom: Groovy rules or issues are missing even though the project uses Groovy.

Fix: confirm the internal API language key. The default mapping is `groovy -> grvy`. Add an explicit override in config or on issue pull:

```bash
python3 scripts/sonar_pull_issues.py \
  --from-file path/to/issues.json \
  --languages groovy \
  --language-key-overrides groovy=grvy \
  --out /tmp/groovy-issues.json
```

### Empty Internal Rule Result

Symptom: internal export returns no usable rules.

Diagnosis:

- Check `SONAR_PROJECT_KEY`.
- Check whether project profiles are assigned.
- Try explicit `--profile-key`.
- Check `.ai-governance/sonar/rules/evidence/sync-report.md` for warnings after any partial run.
- If public fallback is not acceptable, rerun with `--no-fallback` and treat failure as blocking.

### Scanner Not Installed

Symptom: `bash scripts/sonar_scan.sh` exits with `No supported Sonar scanner was found.`

Fix: install one scanner path:

- Maven plus `pom.xml`, or executable `./mvnw`.
- Gradle plus build files, or executable `./gradlew`.
- `sonar-scanner`.

### Maven Or Gradle Scanner Task Missing

Symptom: wrapper finds Maven or Gradle but the Sonar task fails.

Fix:

- Maven: configure Sonar Maven plugin or run the project-approved scanner command.
- Gradle: configure the SonarQube/Sonar plugin and confirm the task name is `sonar`.
- If neither is appropriate, install and configure `sonar-scanner`.

### Copilot Ignoring Local Rules

Symptom: Copilot edits code without referencing rule keys or local KB files.

Fix prompt:

```text
Stop. Before editing, read .skills/sonar-quality-guard/SKILL.md.
Then read only [language] rules from .ai-governance/sonar/rules/normalized/active-rules.by-language.json.
Restate the rule keys you will consider before making changes.
```

### Accidentally Using Public Rules When Internal Rules Should Be Used

Symptom: `sync-report.json` shows `source_type` as `public-default` or `fallback.used` as `true`, but internal rules are required.

Fix:

```bash
python3 scripts/sonar_export_rules.py export \
  --source auto \
  --config .ai-governance/sonar/config.local.json \
  --no-fallback
```

If this fails, resolve internal access before coding.

### Validation Failure

Symptom: `validate` prints missing, stale, or inconsistent generated files.

Fix:

1. Do not hand-edit generated rule files.
2. Regenerate with `export`.
3. Rerun `validate`.
4. If still failing, inspect the specific path named by the error.

### No-New-Issues Failure

Symptom: `sonar_verify_no_new_issues.py` exits nonzero and prints new blocker, critical, or major issues.

Fix:

- Treat output as the repair queue.
- Fix one rule group or one file at a time.
- Pull latest issues again.
- Rerun no-new-issues verification.

## 11. Security And Confidentiality

Rules:

- Never paste tokens into Copilot Chat, docs, commits, issue trackers, or screenshots.
- Never commit real tokens.
- Use `--token-env SONAR_TOKEN`, not a token literal.
- Treat internal synced rule packs as potentially confidential.
- Do not send internal rules to external services unless your organization explicitly permits Copilot to process that repository context.
- The committed public default pack may be committed and shared inside this repo.
- Redaction is built into command recording for token values and internal URLs, but you are still responsible for not placing secrets in prompts or files.

When in doubt:

- Use public default rules for external AI-assisted work.
- Use internal rules only in approved environments.
- Keep `.ai-governance/sonar/config.local.json` local if it contains internal hostnames or profile names that should not be committed.

## 12. Evidence And Verification

After every rule sync, inspect:

```bash
python3 -m json.tool .ai-governance/sonar/rules/evidence/sync-report.json
```

`sync-report.json` records:

- `source_type`: `public-default` or `internal`.
- `sync_mode`: requested mode.
- `languages_requested` and `languages_resolved`.
- `rule_counts_by_language`.
- `rule_counts_by_severity`.
- `profile_keys_used`.
- fallback status and reason.
- warnings.
- commands run.
- `secrets_redacted`.

`sync-report.md` is the readable version for humans and reviews.

For implementation or remediation tasks, evidence should go under:

```text
artifacts/<TASK-ID>/
```

Expected task evidence:

- `results.jsonl`: command outcomes.
- `commands.jsonl`: commands run through evidence tooling.
- `git/diff.patch`: reviewable patch.
- `summary.md`: task result summary.
- command logs under `outputs/`.
- any scope or documentation audits needed by the task.

Minimum verification for this Sonar governance package:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
bash -n scripts/sonar_scan.sh
```

Current active KB evidence should show:

- 1041 active rules.
- Java 763, Kotlin 175, Groovy 62, Scala 41.
- Source type `public-default` unless you intentionally synced internal rules.
- Fallback `false` for committed public-default active KB.

## 13. Maintenance

Refresh the public default pack when:

- SonarSource changes public JVM rule metadata materially.
- You need newer public rule descriptions or severities.
- A review asks for refreshed public provenance.

Public refresh path:

1. Acquire a traceable prepared public snapshot from an approved public SonarSource, SonarQube, SonarCloud, or plugin metadata source.
2. Record source URL/reference, retrieval date, format, command, and transformation path.
3. Import with `import-public-snapshot` or `refresh-public`.
4. Regenerate the active KB with `export --source public`.
5. Run `validate`.
6. Run full tests.
7. Update evidence and `MEMORY.md`.

Regenerate active KB when:

- `.ai-governance/sonar/default-rules/**` changes.
- Internal project profiles change.
- Language key overrides change.
- `sync-report.json` counts do not match expected metadata.
- Validation reports stale generated files.

Avoid stale active KB:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
python3 -m unittest discover -s tests -v
```

After updating rules, do not mark the work complete until the evidence directory contains a non-empty patch, command logs, `results.jsonl`, and `summary.md`.
