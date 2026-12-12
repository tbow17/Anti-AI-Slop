# 09 — User experience and accessibility

**Objective:** Build for intended users and verify complete journeys, not merely isolated screens or functions.

## Mandatory rules
- **UX-001 — User-centred development.** Understand intended users, technical ability, accessibility needs and objectives. Avoid complexity for its own sake.
- **UX-002 — Journey mapping.** For significant features identify entry point, user goal, interactions, decisions, inputs, expected outcomes, confusion/failure points and recovery. Understand how each feature contributes to the overall experience.
- **UX-003 — Interaction efficiency.** Minimise unnecessary steps, repeated inputs, navigation and cognitive load. Do not remove necessary controls, security or functionality merely to reduce clicks.
- **UX-004 — Discoverability.** Provide clear labels, navigation, hierarchy and predictable interactions. Important functionality must be findable without knowledge of the implementation.
- **UX-005 — Feedback.** Provide accurate feedback for significant actions, loading, processing, completion and failures. Never imply success before it occurs.
- **UX-006 — Error prevention and recovery.** Anticipate common mistakes and failure conditions; explain problems and recovery options in clear language. Preserve user-entered information when safe and appropriate.
- **UX-007 — Accessibility.** Apply relevant current accessibility standards and project targets. Address keyboard navigation, focus, semantic structure, screen-reader behaviour, contrast, readable text, input labels, interaction targets and reduced motion where applicable. Combine automated and manual verification as appropriate; do not claim full compliance solely from automated checks.
- **UX-008 — Progressive complexity.** Keep essential actions simple; make advanced features available without overwhelming users. Design for different levels of technical ability.
- **UX-009 — User control.** Allow review, cancellation, reversal and modification where appropriate. Communicate consequences before significant or irreversible actions.
- **UX-010 — Consistency.** Equivalent interactions should behave consistently. Justify intentional differences.
- **UX-011 — Journey verification.** Exercise complete user journeys including expected operation, invalid input, interruption, failure and recovery. Passing component tests alone is insufficient evidence.
- **UX-012 — Measurable assessment.** Define relevant measures such as task steps, completion time, navigation complexity, accessibility, error recovery and completion rate. Distinguish observed user testing from automated checks and AI heuristic judgement; do not invent user research.
- **UX-013 — Continuous improvement.** Use actual feedback, testing and previous knowledge to address weaknesses. Record verified reusable interaction patterns.

## Verification and failure procedure
Link each critical journey to tests and appropriate accessibility evidence. Record limitations where real users, assistive tools or representative devices are unavailable. Correct unmet agreed criteria; do not claim that an experience has been validated with users when it has not.
