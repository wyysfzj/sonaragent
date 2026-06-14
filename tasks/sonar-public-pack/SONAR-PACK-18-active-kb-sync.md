# SONAR-PACK-18 - Active KB Sync

## Objective

Fix the current `review.md` FAIL by regenerating the committed active local Sonar rules knowledge base from the committed 1041-rule public JVM default pack.

## Exact Closure Slice

- Add deterministic freshness regression coverage proving `.ai-governance/sonar/rules/**` cannot remain stale when the committed public default pack changes.
- Regenerate `.ai-governance/sonar/rules/**` from `.ai-governance/sonar/default-rules/**` using public source export for Java, Kotlin, Groovy, and Scala.
- Verify the committed active KB contains 1041 public-default rules and language/severity counts matching `.ai-governance/sonar/default-rules/metadata.json`.
- Update `review.md` only after verification, with PASS only if the stale active KB Major GAP is resolved.
- Update `MEMORY.md` with decision, evidence path, and follow-up status.

## Explicit Non-Closure

- Do not modify `.ai-governance/sonar/default-rules/**`.
- Do not change public rule source provenance, importer formats, internal SonarQube precedence, token handling, or language-key detection behavior.
- Do not invent, hand-author, or inflate rule content.
- Do not refactor unrelated scripts, docs, tests, skills, or agents.

## Allowed Files

- `tasks/sonar-public-pack/SONAR-PACK-18-active-kb-sync.md`
- `tests/test_sonar_export_rules.py`
- `.ai-governance/sonar/rules/raw/public-default.raw.json`
- `.ai-governance/sonar/rules/normalized/active-rules.json`
- `.ai-governance/sonar/rules/normalized/active-rules.by-language.json`
- `.ai-governance/sonar/rules/normalized/active-rules.by-severity.json`
- `.ai-governance/sonar/rules/distilled/sonar-rules-summary.md`
- `.ai-governance/sonar/rules/distilled/high-risk-rules.md`
- `.ai-governance/sonar/rules/distilled/sonar-fix-patterns.md`
- `.ai-governance/sonar/rules/evidence/sync-report.json`
- `.ai-governance/sonar/rules/evidence/sync-report.md`
- `review.md`
- `MEMORY.md`
- `artifacts/SONAR-PACK-18/**`

## TDD Plan

### RED

Add a test that compares the committed public default metadata with the committed active public KB:

- metadata `rule_count` equals active rules count;
- metadata `counts_by_language` equals active rules counts and sync-report language counts;
- metadata `counts_by_severity` equals active rules counts and sync-report severity counts;
- active and sync-report source type is `public-default`.

Expected initial result: the test fails because default pack has 1041 rules while active KB has 4 rules.

### GREEN

Run:

```bash
python3 scripts/sonar_export_rules.py export \
  --source public \
  --languages java,kotlin,groovy,scala \
  --out-dir .ai-governance/sonar/rules \
  --default-rules-dir .ai-governance/sonar/default-rules
```

Expected result: the freshness test passes and active KB has 1041 rules.

### REFACTOR

No refactor unless required by test failure diagnosis.

## Verification Commands

```bash
python3 -m unittest tests.test_sonar_export_rules.SonarExportRulesTests.test_committed_public_active_kb_matches_default_pack -v
python3 -m unittest discover -s tests -v
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
python3 scripts/sonar_export_rules.py summarize --rules-dir .ai-governance/sonar/rules
bash -n scripts/sonar_scan.sh
python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-18
```

## Evidence Path

`artifacts/SONAR-PACK-18/`

Required evidence:

- `results.jsonl`
- `summary.md`
- non-empty `git/diff.patch`
- command logs for RED, export, GREEN, full tests, validate, summarize, shell lint, freshness inspection, and evidence gate

## Grill-Me Decisions

- Is this a default-pack problem? No. The 1041-rule default pack has traceable provenance and is outside this task.
- Is this an internal Sonar precedence/importer problem? No. Existing tests cover those behaviors; changing them would violate non-closure.
- Should freshness live in production validation or regression coverage? Regression coverage is sufficient for this atomic repair because the prompt allows “freshness validation or regression coverage” and requires stale active KB to fail a test or validation command. A committed-state test is the smallest guard.
- Should the generated active KB be committed? Yes. `SonarSkillgoal.md` requires a local normalized rules knowledge base and the current docs/skill directly read `.ai-governance/sonar/rules/**`.

## Diagnose Loop

- Reproduce: committed active KB has 4 rules while default metadata has 1041.
- Minimize: compare `metadata.json` with `normalized/active-rules.json` and `evidence/sync-report.json`.
- Hypothesis: previous public-pack waves generated verification output under `/tmp` to preserve atomicity and did not sync committed active KB.
- Fix: regenerate only `.ai-governance/sonar/rules/**` from the committed default pack.
- Regression: add committed freshness test and run full verification.

## Remaining Follow-Up Task IDs

None expected.
