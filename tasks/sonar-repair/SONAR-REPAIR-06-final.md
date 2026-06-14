# SONAR-REPAIR-06: Final Integration And Review Evidence

## Design References

- `review.md`
- `SonarSkillgoal.md`
- `AGENTS.md`
- `MEMORY.md`
- `docs/superpowers/plans/2026-06-14-sonar-review-repair.md`
- `artifacts/SONAR-REPAIR-01/`
- `artifacts/SONAR-REPAIR-02/`
- `artifacts/SONAR-REPAIR-03/`
- `artifacts/SONAR-REPAIR-04/`
- `artifacts/SONAR-REPAIR-05/`

## Story Shape

- shared_file_density: low
- prereq_dependency_density: high
- be_fe_coupling: none
- evidence_cost: high
- chosen_runbook: final-verification-review

## Exact Closure Slice

Run final integration verification and produce a review report showing every `review.md` finding is resolved or re-reviewed with evidence.

The closed behavior is:

- Full unit tests pass.
- Public export, validation, summarize, pull-issues fixture, no-new-issues check, and shell lint commands pass without writing generated verification outputs into the repository.
- All repair evidence gates validate.
- `MEMORY.md` records final repair evidence and follow-ups.
- A final review report references evidence paths and maps each finding to proof.

## Explicit Non-Closure

- Do not add new product behavior.
- Do not broaden Sonar functionality beyond repaired review findings.
- Do not make unrelated refactors.
- Do not commit changes.

## Remaining Follow-Up Task IDs

None

## Allowed Files

- `review.md`
- `MEMORY.md`
- `.ai-governance/sonar/evidence/implementation-report.md`
- `.ai-governance/sonar/evidence/final-review-report.md`
- `artifacts/SONAR-REPAIR-06/**`

## Verification Commands

- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py check-task tasks/sonar-repair/SONAR-REPAIR-06-final.md`
- `python3 -m unittest discover -s tests -v`
- `python3 scripts/sonar_export_rules.py export --source public --languages java,kotlin,groovy,scala --out-dir /tmp/sonar-repair-06-rules --default-rules-dir .ai-governance/sonar/default-rules`
- `python3 scripts/sonar_export_rules.py validate --rules-dir /tmp/sonar-repair-06-rules`
- `python3 scripts/sonar_export_rules.py summarize --rules-dir /tmp/sonar-repair-06-rules`
- `python3 scripts/sonar_pull_issues.py --from-file tests/fixtures/sonar/internal_issues_search.json --out /tmp/sonar-repair-06-issues.json --markdown-out /tmp/sonar-repair-06-issues.md --languages java,kotlin`
- `python3 scripts/sonar_verify_no_new_issues.py --baseline tests/fixtures/sonar/baseline_issues.json --latest tests/fixtures/sonar/latest_issues.json`
- `bash -n scripts/sonar_scan.sh`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-01`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-02`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-03`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-04`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-05`
- `python3 /Users/cfcc/.codex/skills/atomic-evidence-gates/scripts/evidence_gate.py validate SONAR-REPAIR-06`

## Evidence Path

- `artifacts/SONAR-REPAIR-06/`
