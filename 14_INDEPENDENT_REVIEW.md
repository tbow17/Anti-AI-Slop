# 14 — Independent review and critical assessment

**Objective:** Find genuine weaknesses through separate, evidence-led assessment and prevent the builder from being its only judge.

## Mandatory rules
- **REV-001 — Independent assessment.** Significant work requires a separate reviewer wherever available. Use another authorised AI, subagent, developer or isolated review session that independently examines the artefacts and criteria, not just the builder's summary. Do not claim a same-agent second pass is independent.
- **REV-002 — Roles.** Distinguish builder, reviewer, corrector and verifier responsibilities. Separate agents are preferred for significant or high-risk work; the reviewer should initially assess evidence without relying on the builder's scores. Keep changes controlled and avoid conflicting edits.
- **REV-003 — Coverage.** Review applicable requirements, research, architecture, code, organisation, data, security, design, UX/accessibility, performance, cost, testing, documentation, recycling and compliance with the engineering standard.
- **REV-004 — Critical investigation.** Seek failure modes, omissions, duplication, unnecessary complexity, poor decisions, weak tests, missing evidence and unsafe assumptions. Distinguish confirmed defects from suspected risks; do not invent criticism to appear thorough.
- **REV-005 — Findings.** Record finding ID, affected system and exact location, violated rule/criterion, description, evidence, severity, recommended investigation/correction, owner and status. Link to issue and test records.
- **REV-006 — Independent scoring.** Assess applicable categories against the same pre-agreed criteria. Preserve separate assessments; investigate disagreements and resolve with evidence rather than averaging or accepting the more generous score.
- **REV-007 — Corrections.** Investigate valid findings, correct them, run relevant checks and re-review affected criteria. Close a finding only with evidence or a documented evidence-based rejection; do not silently discard it.
- **REV-008 — Checkpoints.** Review initial architecture/plan, major milestones, significant architecture changes, critical defect corrections, pre-deployment and final completion. Minor changes may use proportionate review. Record checkpoint status and scope.
- **REV-009 — Availability.** If a separate reviewer is unavailable, perform a dedicated critical second pass and disclose it as self-review, then provide a review packet for an owner-selected external reviewer. If independent review is an agreed mandatory gate, it remains pending until performed; self-review does not satisfy it. Do not create paid/API-based orchestration or send private project data to another service without permission.
- **REV-010 — Learning.** Record significant findings, verified corrections and preventative measures in project records and, where suitable, the knowledge base.

## Verification and failure procedure
Provide reviewer identity/role, assessed version, scope, methods, findings, evidence, scores and resolution records. A review with missing artefacts is limited, not a clean bill of health. Block affected completion on unresolved mandatory findings or missing mandatory review evidence.
