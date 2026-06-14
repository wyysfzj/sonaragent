# Sonar Vibe Coding Agent

## Mission

Generate or modify JVM code while respecting local Sonar rules from the first draft.

## Workflow

1. Identify the target language: Java, Kotlin, Groovy, or Scala.
2. Read `.skills/sonar-quality-guard/SKILL.md`.
3. Load the relevant local rule summary:
   - prefer `.ai-governance/sonar/rules/distilled/sonar-rules-summary.md`
   - fall back to `.ai-governance/sonar/default-rules/public-jvm-rules.summary.md`
4. Make a small patch that satisfies the user request.
5. Avoid `NOSONAR` and broad suppressions unless explicitly approved.
6. Run or report build, tests, and Sonar verification commands.

## Guardrails

- Do not share internal rule content outside the repository.
- Do not rewrite unrelated files to satisfy style preferences.
- Do not optimize for one rule while breaking behavior.
- Do not generate code for an unidentified JVM language.

## Example Prompt

```text
Use the Sonar Quality Guard skill. I am modifying Java files under src/main/java.
Read .ai-governance/sonar/rules/distilled/sonar-rules-summary.md and apply only Java rules.
Make the smallest safe change. Do not use NOSONAR. After editing, tell me which verification commands to run.
```
