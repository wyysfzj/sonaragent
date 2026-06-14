# Sonar Public Pack Upgrade Evidence Report

Date: 2026-06-14

## Current Conclusion

PASS for the public JVM default-pack requirement and final repository review.

The committed public default pack is no longer a 4-rule fallback. It is a traceable 1041-rule JVM pack imported from the public SonarCloud rules API under `organization=sonarsource`, committed under `.ai-governance/sonar/default-rules/`, and usable without live public internet during normal development.

The formal repository review conclusion is updated in `review.md` by `SONAR-PACK-17`.

## Public Pack Provenance

- Source: public SonarCloud rules API.
- Source URL template: `https://sonarcloud.io/api/rules/search?organization=sonarsource&languages=java,kotlin,groovy,scala&ps=500&p=<page>`
- Snapshot format: JSON.
- Retrieval date: recorded in `.ai-governance/sonar/default-rules/metadata.json`.
- Transformation path: `/tmp/sonarcloud-public-jvm-rules-snapshot.json -> scripts/sonar_export_rules.py import-public-snapshot -> .ai-governance/sonar/default-rules/`
- Evidence: `artifacts/SONAR-PACK-13/`, `artifacts/SONAR-PACK-14/`, `artifacts/SONAR-PACK-15/`

## Pack Counts

- Total rules: 1041.
- Java: 763.
- Kotlin: 175.
- Groovy: 62.
- Scala: 41.

Severity counts:

- BLOCKER: 75.
- CRITICAL: 196.
- MAJOR: 491.
- MINOR: 260.
- INFO: 19.

## Verification

- `python3 -m unittest discover -s tests -v` passed.
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-public-pack-final --default-rules-dir .ai-governance/sonar/default-rules` passed.
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-public-pack-final` passed.
- `python3 scripts/sonar_export_rules.py summarize --rules-dir /tmp/sonar-public-pack-final` passed.
- `bash -n scripts/sonar_scan.sh` passed.
- Atomic evidence gates passed for `SONAR-PACK-12` through `SONAR-PACK-16`.

## Superseded Condition

The prior conditional acceptance that treated the public default pack as a compact fallback is superseded by `SONAR-PACK-15`. The committed pack now contains traceable public JVM rule metadata and covers all four required JVM languages.

## Remaining Operational Notes

- Internal SonarQube project rules remain higher precedence than the public pack.
- Future public-pack refreshes should continue using `import-public-snapshot` with prepared, traceable JSON, XML, or CSV snapshots.
- Do not invent or hand-author public Sonar rule content for future pack updates.
