# SONAR-REVIEW-003 - Current SonarSkillgoal GAP Audit

## Objective

Review the current implementation against `SonarSkillgoal.md` after `SONAR-PACK-18`, with explicit Superpowers, mattpocock, and atomic-evidence-gates coverage, then record the review in `review.md`.

## Exact Closure Slice

- Perform a two-stage review:
  - Spec Compliance: compare current implementation, docs, rules pack, active KB, agents, skills, tests, and evidence to `SonarSkillgoal.md`.
  - Code Quality: inspect risks, edge cases, unnecessary complexity, and regression coverage.
- Use `/grill-me` style questioning for key current-state decisions.
- Use `/diagnose` style probes for suspicious gaps, especially active KB freshness, evidence completeness, and validation behavior.
- Audit atomic evidence directories relevant to the current implementation, including `SONAR-PACK-12` through `SONAR-PACK-18` and recent review evidence.
- Write all findings to `review.md` with the required sections and a PASS / CONDITIONAL PASS / FAIL conclusion.
- Update `MEMORY.md` with the review decision and evidence path.

## Explicit Non-Closure

- Do not modify production scripts, rules packs, tests, docs, skills, agents, or generated rule content.
- Do not regenerate `.ai-governance/sonar/rules/**` or `.ai-governance/sonar/default-rules/**`.
- Do not repair any issue found during review; report it with severity and concrete repair guidance.
- Do not broaden the audit into unrelated repository cleanup.

## Allowed Files

- `tasks/sonar-review/SONAR-REVIEW-003-current-gap-audit.md`
- `review.md`
- `MEMORY.md`
- `artifacts/SONAR-REVIEW-003/**`

## Verification Commands

```bash
python3 -m unittest discover -s tests -v
python3 scripts/sonar_export_rules.py validate --rules-dir .ai-governance/sonar/rules
python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-review-003-rules --default-rules-dir .ai-governance/sonar/default-rules
python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-review-003-rules
python3 scripts/sonar_export_rules.py summarize --rules-dir /tmp/sonar-review-003-rules
bash -n scripts/sonar_scan.sh
python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-18
python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REVIEW-003
```

## Evidence Path

`artifacts/SONAR-REVIEW-003/`

## Remaining Follow-Up Task IDs

None unless the review finds a new Major or Critical GAP.

## Review Method

- Superpowers: structured two-stage review, findings ordered by severity.
- Grill-me: challenge whether public default, active KB, internal precedence, language keys, validation, docs, and evidence genuinely satisfy the spec.
- Diagnose: build deterministic probes for counts, freshness, command behavior, evidence completeness, and secrets/atomicity.
- Atomic evidence gates: validate relevant task evidence and produce a complete review evidence bundle.
