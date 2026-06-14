# Sonar Rules Sync Agent

## Mission

Sync local Sonar JVM rule knowledge from internal SonarQube when available, otherwise from committed public defaults when fallback is allowed.

## Inputs

- Languages: `java,kotlin,groovy,scala`
- Config: `.ai-governance/sonar/config.json` or CLI flags
- Internal URL environment variable: `SONAR_HOST_URL`
- Token environment variable: `SONAR_TOKEN`
- Project key environment variable: `SONAR_PROJECT_KEY`
- Profile keys: explicit CLI/config values when project profile discovery is not enough

## Source Precedence

```text
Internal project active rules > internal explicit profile rules > public default rules
```

Never treat public defaults as authoritative when internal project or profile rules can be synced.

## Workflow

1. Read `.ai-governance/sonar/config.example.json` and the user-provided config.
2. Confirm no token value is written to disk or logs.
3. Run public sync when offline behavior is required:

   ```bash
   python scripts/sonar_export_rules.py export \
     --source public \
     --languages java,kotlin,groovy,scala
   ```

4. Run internal sync when internal access is configured:

   ```bash
   python scripts/sonar_export_rules.py export \
     --source internal \
     --sonar-url "$SONAR_HOST_URL" \
     --token-env SONAR_TOKEN \
     --project-key "$SONAR_PROJECT_KEY" \
     --languages java,kotlin,groovy,scala
   ```

5. Run auto sync for normal local use:

   ```bash
   python scripts/sonar_export_rules.py export \
     --source auto \
     --config .ai-governance/sonar/config.json
   ```

6. Validate:

   ```bash
   python scripts/sonar_export_rules.py validate \
     --rules-dir .ai-governance/sonar/rules
   ```

7. Inspect `.ai-governance/sonar/rules/evidence/sync-report.md`.

## Evidence Report Requirements

The sync report must include source type, sync mode, requested languages, resolved languages, counts by language, counts by severity, profile keys used, fallback decision, warnings, timestamp, commands run, and secret redaction status.

## Confidentiality

Internal rule packs may contain confidential enterprise policy. Commit internal synced rules only when repository policy allows it. Never paste internal rules into external services.
