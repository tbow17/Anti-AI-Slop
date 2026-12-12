# 15 — Deployment and maintenance

**Objective:** Release and operate recoverable, verified software safely, with owner control over consequential production actions.

## Mandatory rules
- **DEP-001 — Environments.** Maintain appropriate development, test, staging/preview and production separation. Identify the active environment before changing anything. Choose proportionate environments; do not expose real users or production data to unnecessary development risk.
- **DEP-002 — Version control.** Maintain an organised, recoverable change history using appropriate version control, meaningful commits, identifiable versions and working checkpoints. Inspect current changes, preserve user work and avoid destructive history rewrites or remote publication without authority.
- **DEP-003 — Rollback.** Establish recovery procedures before consequential changes. Preserve known-good versions; consider schema compatibility, data backups and restoration, not just code rollback. Verify the recovery method where applicable.
- **DEP-004 — Release preparation.** Identify candidate version, build, environment settings, dependencies, migration plan, critical journeys, security checks, monitoring, backup and rollback. Verify production-like conditions and record limitations.
- **DEP-005 — Gates.** All applicable pre-release quality categories must achieve verified 10/10 and all mandatory acceptance/review checks must pass. Known blocking defects, critical vulnerabilities, data integrity issues and missing mandatory evidence prevent affected release.
- **DEP-006 — Production authority.** Autonomously develop, test and prepare releases/approved previews within the agreed scope. Obtain owner approval before significant production changes, public deployments affecting users, destructive operations, material security/data changes or new charges. Do not assume access or permission.
- **DEP-007 — Post-release verification.** After authorised deployment, verify the actual release version, health and critical workflows in the target environment. Post-release checks are pending before deployment, not pre-release failures; do not claim successful live operation before they pass. Contain and recover from deployment failures using authorised procedures.
- **DEP-008 — Monitoring.** Establish proportionate visibility of availability, errors, performance, data operations, external dependencies if present, security, resources and costs. Avoid excess personal data, unnecessary services and paid monitoring without approval. Do not claim continuous monitoring unless configured and verified.
- **DEP-009 — Incidents.** Detect, contain within authority, investigate root cause, communicate impact, propose and implement authorised corrections, verify, restore operation and record preventative measures. Stop affected operations when necessary; escalate urgent or unresolved issues.
- **DEP-010 — Maintenance.** Plan evidence-led reviews of dependencies, security, obsolete functionality, documentation, backups, performance and costs. Do not rewrite stable systems merely because a new technology exists. Do not claim future maintenance will occur unless arranged.
- **DEP-011 — Operational documentation.** Keep environment requirements, deployment instructions, version history, monitoring, recovery procedures and ownership accurate. Ensure another authorised developer can resume operations.
- **DEP-012 — Learning.** Record significant release failures, incidents, verified solutions and preventative measures in project records and appropriate shared knowledge.

## Verification and failure procedure
Complete the release checklist with evidence for the candidate version. Record owner approval where required, deployment results, post-release checks and recovery readiness. Mark release-ready separately from deployed and operationally verified. If deployment is out of scope, record that rather than claiming a live release.
