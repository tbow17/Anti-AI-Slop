# Verification — TEST

## Before and during work
Run actual acceptance, failure, regression and integration tests as applicable. Exercise primary user journeys, accessible interaction, security and recovery; distinguish mock/local from live.

Check artifact completion and explicit constraints separately using [behavioral checks](../06-Verification/Behavioral-Checks.md).

## Consult now
03-Standards/Testing/Testing.md; applicable specialist standards; 06-Verification/README.md. Also consult any newly triggered standard; recover truncated content.

## Evidence
Preserve commands, results, environment, revision and limitations. Link each criterion to evidence. Fix failures and retest; do not weaken criteria.

## Gate
All applicable mandatory checks for the target pass or record actual blocked/unverified state; do not misclassify. Run the verifier or manual check; a successful file read is not evidence of quality.

For visual work, consult `05-Design-System/Visual-Review/Visual-Review.md` and the short anti-slop audit card; apply only relevant checks.

For significant visual work, record the nine owner design checks in TEST-UI-01, linking the same rendered and interaction evidence used for TEST-02 where appropriate. Do not mark either complete from a screenshot or heuristic scan alone. Optional `06-Verification/Checks/ui_diagnostics.py` reports measurable browser signals, not design quality.

**END OF PHASE CARD**
