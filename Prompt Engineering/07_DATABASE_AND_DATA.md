# 07 — Database and data management

**Objective:** Maintain structured, authoritative, secure, recoverable information. Use an application database when justified, not merely to satisfy a rule.

## Mandatory rules
- **DATA-001 — Deliberate storage.** Plan data models and storage before implementing dependent functionality. Choose storage according to actual persistence, integrity, access, reliability, performance and cost requirements. A static site or simple tool may not need a database; document why.
- **DATA-002 — Single source of truth.** Define the authoritative source of significant data. Avoid duplicate stores and inconsistent records; when caches, replicas or derived data are justified, define synchronisation, invalidation and ownership.
- **DATA-003 — Data registry.** Record model/table or equivalent ID, storage location, field definitions, types, constraints, relationships, responsible systems, read/write access, retention and recovery requirements. Do not include actual sensitive records in shared documentation.
- **DATA-004 — Data flows.** Map how information enters, is validated, processed, stored, retrieved, displayed, exported or deleted. Identify boundaries, responsible systems and failure scenarios. Verify complete workflows.
- **DATA-005 — Integrity.** Enforce appropriate validation, uniqueness, constraints and relationships at trusted boundaries. Use transactions or equivalent consistency mechanisms when related operations must succeed together. Address concurrency, retries and duplicate submissions when applicable.
- **DATA-006 — Persistence.** Information requiring persistence must survive expected restarts and deployments. Never substitute temporary memory, hardcoded data or browser storage for required authoritative persistence. Browser storage is acceptable for suitable local-only or non-sensitive uses when explicitly justified.
- **DATA-007 — Migrations.** Inspect existing schemas before changing them. Version, document and test changes with representative safe data; assess compatibility and potential loss. Establish backup/recovery and obtain approval for destructive or hard-to-reverse changes involving important data.
- **DATA-008 — Environment separation.** Separate development, testing and production data appropriately. Use synthetic or properly authorised and protected test data; avoid exposing production information in fixtures or logs.
- **DATA-009 — Access.** Restrict reading, creation, modification and deletion to authorised users and systems. Validate ownership and permissions at trusted boundaries. Use minimum necessary access and safe query mechanisms.
- **DATA-010 — Ownership and portability.** Know where data is stored, who controls it, how it can be exported and how it could be migrated. Assess provider restrictions, charges, dependencies and exit options; avoid unnecessary lock-in.
- **DATA-011 — Backup and recovery.** Establish backup frequency, retention and restoration procedures according to data importance. Verify actual restoration safely where applicable and record results. Do not assume a backup is usable merely because it exists.
- **DATA-012 — Efficiency.** Retrieve only needed information; measure queries and resource usage before optimising. Avoid unnecessary duplicate requests or storage.
- **DATA-013 — Verification.** Test applicable create/read/update/delete operations, relationships, validation, authorisation, persistence, concurrent behaviour, migrations and recovery.

## Verification and failure procedure
Link data models and flows to actual implementation and test evidence. Stop affected operations on material integrity or access failures; investigate, contain and report. Verify restoration or migration before claiming recoverability. Never expose secrets or sensitive user records in evidence.
