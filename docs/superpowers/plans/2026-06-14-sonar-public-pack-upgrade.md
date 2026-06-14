# Sonar Public Pack Upgrade Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Upgrade the committed public JVM Sonar default pack from a 4-rule seed to a usable, traceable default pack covering Java, Kotlin, Groovy, and Scala.

**Architecture:** Keep `scripts/sonar_export_rules.py` as the single normalizer/importer and commit generated public default files under `.ai-governance/sonar/default-rules/`. Use an official public source or mark the source task BLOCKED; do not invent rule content.

**Tech Stack:** Python 3.11 stdlib, public Sonar rule JSON snapshots, Markdown docs, `unittest`, Atomic Evidence Gates.

---

## Story Shape

- shared_file_density: medium
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-prereq-heavy-story

## Brainstorming Result

Intent:

- Replace the seed pack with traceable public rule data that normal development can use offline.
- Preserve existing internal SonarQube behavior and importer behavior unless source compatibility requires a narrow change.
- Keep the committed pack reviewable: metadata must record source, retrieval/import command, counts, and that the pack is not a demo seed.

Constraints:

- No fabricated Sonar rule content.
- No broad refactor.
- No internal URLs, tokens, or private rule content.
- Use public/official SonarSource, SonarQube, SonarCloud, or plugin rule metadata sources.
- If no traceable source is available, stop with BLOCKED evidence.

## Grill-Me Decision Questions

1. Can we close this by adding more hand-authored rules?
   - Answer: No. Every rule must trace to a public source or prepared snapshot.

2. Should the existing importer be replaced?
   - Answer: No. Use it unless the selected source format cannot be represented as JSON/XML/CSV with the existing schema.

3. Should generated active rules under `.ai-governance/sonar/rules/**` be updated in the pack generation task?
   - Answer: No. The target is `.ai-governance/sonar/default-rules/**`; final verification exports active rules to `/tmp`.

4. What is enough for unconditional PASS?
   - Answer: A committed default pack with materially more than 4 rules, all four JVM languages present, provenance recorded, tests proving it is no longer a seed, and current export/validate evidence passing.

## Diagnose Feedback Loops

- Source loop: probe official/public rule sources and record exact status, response shape, language coverage, and selected source.
- Compatibility loop: run existing importer tests; add a failing test only when the selected source exposes a format mismatch.
- Generation loop: import the prepared snapshot, inspect metadata/rule counts, and validate exported active rules from `/tmp`.
- Final review loop: run tests, export/validate/summarize, evidence gates, and update `review.md` to PASS only when evidence proves the public pack requirement.

## Wave Decomposition

### Wave 12: Planning

Task: `tasks/sonar-public-pack/SONAR-PACK-12-planning.md`

Closure:

- Create this plan and atomic task files for source discovery, compatibility, pack generation, validation/docs, and final review.

### Wave 13: Source Discovery And Decision

Task: `tasks/sonar-public-pack/SONAR-PACK-13-source-discovery.md`

Closure:

- Identify and record a traceable public JVM Sonar rule source.
- Produce `public-rules-source-decision.md`.
- BLOCK if no acceptable source is available.

### Wave 14: Importer Compatibility

Task: `tasks/sonar-public-pack/SONAR-PACK-14-importer-compatibility.md`

Closure:

- Prove the selected snapshot can be imported through existing JSON/XML/CSV importer, or make the smallest tested importer change required.

### Wave 15: Public Pack Generation

Task: `tasks/sonar-public-pack/SONAR-PACK-15-public-pack-generation.md`

Closure:

- Generate and commit `.ai-governance/sonar/default-rules/**` from the selected traceable source.
- Update tests proving the pack is no longer a 4-rule seed.

### Wave 16: Validation And Docs

Task: `tasks/sonar-public-pack/SONAR-PACK-16-validation-docs.md`

Closure:

- Update docs/evidence to remove the offline seed limitation and record the new committed pack provenance.

### Wave 17: Final Review

Task: `tasks/sonar-public-pack/SONAR-PACK-17-final-review.md`

Closure:

- Run current verification and update `review.md` to PASS only if all completion criteria are proven.

## Dependency Order

1. `SONAR-PACK-12-PLANNING`
2. `SONAR-PACK-13-SOURCE-DISCOVERY`
3. `SONAR-PACK-14-IMPORTER-COMPATIBILITY`
4. `SONAR-PACK-15-PUBLIC-PACK-GENERATION`
5. `SONAR-PACK-16-VALIDATION-DOCS`
6. `SONAR-PACK-17-FINAL-REVIEW`

## Stop Conditions

- Stop at Wave 13 with BLOCKED evidence if no official/traceable machine-readable source can be obtained.
- Stop if the source lacks all four JVM languages and no second traceable source can fill the gap.
- Stop if importer changes would broaden behavior beyond public snapshot compatibility.
- Stop if any evidence gate detects out-of-scope files.
