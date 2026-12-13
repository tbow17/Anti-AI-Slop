# Testing and verification

**Trigger:** every change, proportionate to its scope and risk.

- TEST-01: register measurable acceptance criteria and test methods before or alongside implementation. Link criteria to tests and preserve expected outcomes. Write regression tests for defects; show failure on old behaviour where practical.
- TEST-02: test normal, boundary, invalid, failure, recovery and integration behaviour as applicable. Exercise primary workflows end to end, not only individual components. Use representative safe data and environments. Test permissions and data invariants where relevant.
- TEST-03: distinguish unit, contract, integration, end-to-end, manual and external/live tests. Mock/sandbox results must be labelled and cannot prove real production operation. No authorised credentials means a real integration may remain blocked.
- TEST-04: run actual checks with appropriate tools. Record command, version, environment, expected/actual result, exit code, evidence path and assessed revision or snapshot. Preserve reusable scripts and fixtures; do not claim unrun or truncated output as success.
- TEST-05: investigate failures before changing code or tests. Do not weaken tests or acceptance criteria to obtain a pass. If a test is wrong, prove the issue and preserve its intended strictness. Rerun affected and regression checks after correction.
- TEST-06: test rendered states and supported environments when relevant; specify browser/device/OS scope rather than pretending universal coverage. Run security, accessibility, performance and recovery checks according to active risks. Use independent judgement for subjective quality.
- TEST-07: invalidate stale evidence after changes; link to actual outputs rather than duplicating manually maintained counts. Disclose blocked/unverified results separately from failed checks. Final acceptance requires current evidence for all mandatory criteria for that target.

Evidence: repeatable tests, raw outcomes, manual procedures and explicit limitations.

**END OF STANDARD**
