# Public JVM Sonar Rules Source Decision

Date: 2026-06-14

## Decision

Use the public SonarCloud rules API as the traceable source for the committed public JVM default pack.

Selected source:

```text
https://sonarcloud.io/api/rules/search?organization=sonarsource&languages=java,kotlin,groovy,scala&ps=500&p=<page>
```

## Why This Source

- It is an official public SonarCloud API endpoint.
- It returns machine-readable JSON.
- It exposes rule metadata with keys, names, severities, types, tags, parameters, language keys, and status.
- It supports pagination.
- It covers all required JVM languages.

## Language Key Decision

Public SonarCloud language keys:

```text
java
kotlin
groovy
scala
```

This differs from the internal/default Groovy key override `grvy`. The public snapshot should preserve the public `groovy` key in raw data; normalization maps it to canonical `groovy`.

## Evidence

Captured probes:

- `artifacts/SONAR-PACK-13/outputs/20260614T165225_probe-sonarcloud-java-org.log`
- `artifacts/SONAR-PACK-13/outputs/20260614T165309_parse-sonarcloud-counts.log`
- `artifacts/SONAR-PACK-13/outputs/20260614T165331_parse-sonarcloud-groovy-key.log`
- `artifacts/SONAR-PACK-13/outputs/20260614T165358_parse-sonarcloud-jvm-public-keys.log`
- `artifacts/SONAR-PACK-13/outputs/20260614T165419_parse-sonarcloud-pagination.log`

Observed counts:

```json
{
  "java": 763,
  "kotlin": 175,
  "groovy": 62,
  "scala": 41,
  "combined": 1041
}
```

Pagination evidence:

```json
{
  "p": 1,
  "ps": 500,
  "rules_on_page": 500,
  "total": 1041
}
```

## Rejected Source Paths

- Hand-authored expansion: rejected because it would fabricate rule content.
- The previous 4-rule fixture snapshot: rejected because it is an offline seed, not a usable public default pack.
- Internal SonarQube: rejected for this task because the target is public default rules and internal content may be confidential.

## Retrieval Plan

Fetch pages from the selected SonarCloud API until `len(rules) >= total`, combine them into a prepared JSON snapshot, and import that snapshot through `scripts/sonar_export_rules.py import-public-snapshot`.

The generated raw snapshot must record:

- source API URL template;
- organization parameter;
- requested public language keys;
- retrieval timestamp;
- page count;
- rule count;
- source decision evidence path;
- import command.

## Blocker Status

Not blocked. A traceable official public JSON source is available.
