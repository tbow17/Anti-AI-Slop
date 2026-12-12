# 12 — Testing and verification

**Objective:** Prove that the implementation satisfies requirements and works across relevant normal, failure and recovery scenarios.

## Mandatory rules
- **TEST-001 — Evidence.** Code generation and successful compilation do not prove behaviour. Every significant requirement must have an identifiable verification method and evidence.
- **TEST-002 — Plan tests first.** Establish acceptance criteria, test scenarios, environments, fixtures, tools and required evidence before implementation. Select methods according to scope, risk and dependencies; document why a material method is inapplicable.
- **TEST-003 — Continuous verification.** Run relevant checks throughout development and before dependent stages. Do not defer all tests to the end. Establish a baseline when modifying existing code; distinguish pre-existing failures from regressions and stop affected work on blocking failures.
- **TEST-004 — Coverage.** Consider static analysis, formatting, typing, compilation, unit, integration, end-to-end, regression, security, performance, rendered visual, accessibility, data integrity and recovery testing. Verify meaningful behaviour and risk, not merely numerical coverage. Include actual user journeys.
- **TEST-005 — Failure cases.** Test relevant invalid inputs, boundary conditions, interruptions, duplicate actions, timeouts, unavailable dependencies, permission failures and recovery. Do not test only happy paths.
- **TEST-006 — Real integrations.** Verify actual communication between dependent systems and any approved external services in authorised safe environments. Test doubles and mocks support development but cannot prove real integration behaviour. External services not in scope require no setup.
- **TEST-007 — Test records.** Record test ID, requirement/system IDs, scenario, method and command or manual steps, environment/version, expected and actual result, execution date, status and evidence location. Use Pass, Fail, Not run, Blocked or justified N/A. Preserve useful output with secrets redacted.
- **TEST-008 — Failed tests.** Stop affected/dependent work, investigate root cause, report findings, correct the implementation, rerun the failed test and related regression tests, then record evidence. Do not ignore failures or build on unverified foundations.
- **TEST-009 — Integrity of checks.** Never claim an unexecuted test passed, remove valid failing tests, weaken assertions, alter fixtures to hide faults or disable checks to manufacture success. Correct genuinely invalid tests only with documented evidence and unchanged agreed requirements.
- **TEST-010 — Regression protection.** Where practical create a reproducible regression test for every significant defect. Demonstrate detection of the original failure when safe and feasible; demonstrate the corrected behaviour passes. Explain any limitation and record a preventative lesson.
- **TEST-011 — Automation.** Use suitable repeatable local checks and, where approved and available, version-control/CI checks for formatting, typing, builds, tests and dependency security. Configure blocking gates for required checks. Do not require external API-based orchestration or paid tools.
- **TEST-012 — Completion states.** Distinguish generated, compiled, functionally tested, integrated, verified against acceptance criteria, and release-ready. A state is attained only when its own applicable evidence exists; a successful build does not imply later states.
- **TEST-013 — Limitations.** Record unavailable environments, credentials, devices, tools, tests or representative data. Use Unverified for unsupported quality claims. Request owner assistance when required; no invented results or silent N/A.
- **TEST-014 — Release checks.** Before release, execute mandatory applicable checks against the candidate version; unresolved blocking defects, integrity issues, critical vulnerabilities and missing mandatory evidence prevent affected release.

## Verification and failure procedure
Maintain the requirement-to-test matrix. Inspect actual execution evidence, including failure cases and regression results; rerun affected checks after significant changes. Report pass/fail/not-run status accurately and apply the quality gate in section 13. No evidence means no verified completion.
