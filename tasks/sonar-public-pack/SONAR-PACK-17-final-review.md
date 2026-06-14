# SONAR-PACK-17: Final Public Pack Review

## Design References

- `SonarSkillgoal.md`
- `review.md`
- `.ai-governance/sonar/default-rules/metadata.json`
- `artifacts/SONAR-PACK-13/`
- `artifacts/SONAR-PACK-14/`
- `artifacts/SONAR-PACK-15/`
- `artifacts/SONAR-PACK-16/`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Run final verification and update `review.md` to PASS only if the original public default pack requirement is proven.

The closed behavior is:

- Full tests pass.
- Public export from the committed default pack to `/tmp/sonar-public-pack-final` passes.
- Validation and summarize pass for `/tmp/sonar-public-pack-final`.
- `bash -n scripts/sonar_scan.sh` passes.
- Atomic evidence gates pass for current public-pack tasks.
- `review.md` final conclusion is PASS only when evidence proves the public pack is upgraded and traceable.
- `MEMORY.md` records final source provenance, evidence paths, and follow-ups.

## Explicit Non-Closure

- Do not modify importer behavior.
- Do not modify rule pack contents.
- Do not rewrite historical artifact logs.
- Do not commit changes.

## Remaining Follow-Up Task IDs

None

## Allowed Files

- `review.md`
- `MEMORY.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `artifacts/SONAR-PACK-17/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-public-pack/SONAR-PACK-17-final-review.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-public-pack-final --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-public-pack-final`
- `python3 scripts/sonar_export_rules.py summarize --rules-dir /tmp/sonar-public-pack-final`
- `bash -n scripts/sonar_scan.sh`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-12`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-13`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-14`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-15`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-16`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-17`

## Evidence Path

- `artifacts/SONAR-PACK-17/`
