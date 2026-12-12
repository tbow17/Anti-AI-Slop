# Project record structure — template

Create records in the project's own `Documentation/` folder, not inside the canonical standard. For smaller projects, combine related records with clear headings and IDs; for larger projects split into meaningful subfolders. Do not prepopulate facts, scores, tests, approvals or statuses that have not been established.

| Record | Required information |
|---|---|
| PROJECT.md | Owner, purpose, confirmed scope, exclusions, users, constraints, current standard version |
| REQUIREMENTS.md | Requirement IDs, priority, acceptance criteria, dependencies, implementation/test links, status |
| ARCHITECTURE.md | System boundaries, interfaces, diagrams, constraints, trade-offs |
| SYSTEM_REGISTRY.md | System IDs, path, responsibility, entry points, dependencies, interfaces, tests/issues |
| DATA_REGISTRY.md | Model IDs, location, fields/types, ownership, constraints, access, retention, backup |
| WORKFLOWS.md | User journeys, data flows, interactions and failure/recovery paths |
| RESEARCH.md | Questions, source links/versions, findings, alternatives, recycling candidates |
| DECISIONS.md | Decision IDs, context, options, reasoning, consequences, approval |
| DEVELOPMENT_PLAN.md | Stages, order, dependencies, criteria, risks, approvals, recovery and review checkpoints |
| PROGRESS.md | Active stage, completed/blocked/pending work, evidence, next action |
| ISSUES.md | Issue ID, symptom, location, root cause, attempts, correction, verification, prevention |
| TESTING.md | Test IDs, requirements, expected/actual results, environment, status, evidence |
| QUALITY.md | Applicable categories, criteria, evidence, scores, findings, reviewer status |
| DEPLOYMENT.md | Environments, release candidate, approval, checklist, backup/rollback, post-release checks |
| CHANGELOG.md | Versioned significant changes, links to decisions/issues |
| HANDOVER.md | Current context, outstanding blockers, exact files, next safe step |

Use additional templates in this folder to create the relevant records. Use stable IDs such as REQ-001, SYS-001 (project registry ID, distinct from rule IDs by context), DEC-001, ISSUE-001, TEST-001 and FIND-001. Record the engineering rule ID separately from the project record ID. Link to actual evidence or commit references when available. Never store credentials or sensitive user data in records.
