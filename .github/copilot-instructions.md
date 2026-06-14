# Copilot Instructions

Before generating or modifying JVM code, VS Code Copilot must:

1. Read `.skills/sonar-quality-guard/SKILL.md`.
2. Read local Sonar distilled rules for the target language from `.ai-governance/sonar/rules/distilled/` when present, otherwise from `.ai-governance/sonar/default-rules/public-jvm-rules.summary.md`.
3. Prefer minimal, safe, semantic-preserving changes.
4. Avoid suppressing issues with `NOSONAR` unless explicitly approved.
5. Run or request verification commands after code generation.
6. Produce small patches instead of broad refactors.
7. Respect internal rule confidentiality and never expose internal rules, tokens, URLs, project keys, or private findings outside this repository.

Sonar source precedence:

```text
Internal project active rules > internal explicit profile rules > public default rules
```

Supported JVM languages are Java, Kotlin, Groovy, and Scala.
