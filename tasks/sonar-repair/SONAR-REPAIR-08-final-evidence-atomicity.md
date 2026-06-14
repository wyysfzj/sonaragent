# SONAR-REPAIR-08: Final Evidence Atomicity

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `tasks/sonar-repair/SONAR-REPAIR-06-final.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `artifacts/SONAR-REPAIR-06/`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: medium
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: P0-single-lane-story

## Exact Closure Slice

Supersede the non-atomic final verification evidence by running final verification commands in this task without writing generated Sonar rule outputs to the repository.

The closed behavior is:

- `tasks/sonar-repair/SONAR-REPAIR-06-final.md` no longer instructs verification-only export or summarize commands to write `.ai-governance/sonar/rules/**`.
- New final verification commands write generated rules to `/tmp/sonar-repair-08-rules`.
- The final review report states that `artifacts/SONAR-REPAIR-08/` supersedes the non-atomic `SONAR-REPAIR-06` final verification evidence.
- Evidence validation for this task passes.

## Explicit Non-Closure

- Do not modify Python implementation behavior.
- Do not modify `.ai-governance/sonar/rules/**`.
- Do not modify public default rule pack contents.
- Do not rewrite historical `artifacts/SONAR-REPAIR-06/**` logs.
- Do not commit changes.

## Remaining Follow-Up Task IDs

- `SONAR-REPAIR-09-LANGUAGE-WARNING-DOCS`
- `SONAR-REPAIR-10-PUBLIC-PACK-ACCEPTANCE`
- `SONAR-REPAIR-11-FINAL-CURRENT-REVIEW`

## Allowed Files

- `tasks/sonar-repair/SONAR-REPAIR-06-final.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `MEMORY.md`
- `artifacts/SONAR-REPAIR-08/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-08-final-evidence-atomicity.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-repair-08-rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-repair-08-rules`
- `python3 scripts/sonar_export_rules.py summarize --rules-dir /tmp/sonar-repair-08-rules`
- `python3 scripts/sonar_pull_issues.py --from-file tests/fixtures/sonar/internal_issues_search.json --out /tmp/sonar-repair-08-issues.json --markdown-out /tmp/sonar-repair-08-issues.md --languages java,kotlin`
- `python3 scripts/sonar_verify_no_new_issues.py --baseline tests/fixtures/sonar/baseline_issues.json --latest tests/fixtures/sonar/latest_issues.json`
- `bash -n scripts/sonar_scan.sh`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-08`

## Evidence Path

- `artifacts/SONAR-REPAIR-08/`
