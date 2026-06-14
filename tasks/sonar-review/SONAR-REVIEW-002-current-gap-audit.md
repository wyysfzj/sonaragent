# SONAR-REVIEW-002: Current SonarSkillgoal Gap Audit

## Design References

- `AGENTS.md`
- `MEMORY.md`
- `SonarSkillgoal.md`
- `review.md`
- `.ai-governance/sonar/default-rules/metadata.json`
- `scripts/sonar_export_rules.py`
- `tests/test_sonar_export_rules.py`
- `artifacts/SONAR-PACK-12/` through `artifacts/SONAR-PACK-17/`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: medium
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Perform a Reviewer Agent audit of current implementation and documentation against `SonarSkillgoal.md`, using:

- Superpowers two-phase review: Spec Compliance, then Code Quality.
- `grill-me` style questioning for key public-pack and internal precedence decisions.
- `diagnose` structure for any suspicious behavior, evidence gaps, or validation failures.
- atomic-evidence-gates audit of relevant `artifacts/<TASK-ID>/` evidence.

The closed output is an updated `review.md` containing:

- GAP summary
- Spec Compliance checks
- deep findings
- evidence completeness and atomicity audit
- severity-ranked issues
- actionable repair suggestions
- final PASS / CONDITIONAL PASS / FAIL conclusion

## Explicit Non-Closure

- Do not modify implementation logic.
- Do not modify public default pack contents.
- Do not modify tests except if a separate implementation task is created.
- Do not rewrite historical artifact logs.
- Do not commit changes.

## Remaining Follow-Up Task IDs

None unless the review finds a Major or Critical gap.

## Allowed Files

- `review.md`
- `MEMORY.md`
- `tasks/sonar-review/SONAR-REVIEW-002-current-gap-audit.md`
- `artifacts/SONAR-REVIEW-002/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-review/SONAR-REVIEW-002-current-gap-audit.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-review-002-rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-review-002-rules`
- `python3 scripts/sonar_export_rules.py summarize --rules-dir /tmp/sonar-review-002-rules`
- `bash -n scripts/sonar_scan.sh`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-12`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-13`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-14`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-15`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-16`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-PACK-17`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REVIEW-002`

## Evidence Path

- `artifacts/SONAR-REVIEW-002/`
