# Isolate a UI rendering defect

**Use when:** CSS browser debug alignment overflow animation.

## Procedure
Reproduce at affected viewport/state. Inspect computed styles, box dimensions, inherited typography and event state. Reduce to smallest failing case; correct root cause rather than hiding overflow. Add a regression assertion when practical.

## Evidence
Reproduction, measured cause, fix and recheck. Record in existing project state; load only relevant standards.

**END OF SKILL**
