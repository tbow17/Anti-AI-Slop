# Data and integrity

**Trigger:** persistent, shared, financial, sensitive or business-critical data; data transformations and migrations.

- DATA-01: identify authoritative owner/source, schema, field meanings, location, access, lifecycle, retention and consumers. Prefer one source of truth; derived/cached copies need synchronisation and tests. Do not invent records or confuse examples with real data.
- DATA-02: validate input and invariants at trust boundaries. Handle nulls, duplicates, concurrency, time zones, numeric precision, transactions, idempotency and partial failure as applicable. Use safe query/serialization methods; enforce constraints at the appropriate layer.
- DATA-03: distinguish real, test and sample data; isolate environments and minimise sensitive fields. Never log secrets or use real personal data for convenience. Define deletion/retention and access control with accountable authority.
- DATA-04: plan compatible migrations with backups and rollback or forward recovery. Test migration against representative safe data, verify restore when consequential, and obtain authority for destructive or irreversible changes. Don't claim recovery from an untested backup.
- DATA-05: validate read/write flows, reconciliation, interruption and recovery. Financial amounts, permissions and inventory must be authoritative, not client-controlled. External source truth and commercial facts require confirmation.

Evidence: data map or registry proportional to risk; integrity tests and migration/recovery evidence where relevant.

**END OF STANDARD**
