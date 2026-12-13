# API failure and recovery contract

**Use when:** API HTTP integration timeout retries errors idempotency.

## Procedure
Define requests, responses, validation, timeouts, error semantics and retry policy. Avoid blind retries of consequential operations. Test malformed inputs, unavailable services and recovery; verify no fake success or duplicate action.

## Evidence
Contract and success/failure test results. Record in existing project state; load only relevant standards.

**END OF SKILL**
