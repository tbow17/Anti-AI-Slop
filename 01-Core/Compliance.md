# State, compliance and recovery

Use a single project-local `.engineering/state.json` as the authoritative record: version, requested/verified delivery state, execution mode, authority, scope, risk triggers, current phase, criteria, decisions, issues, blockers, evidence references and gate status. Evidence lives separately, with stable IDs and current revision/fingerprint. A small project can use one concise evidence document plus actual tests. Do not duplicate manually generated test counts or maintain competing status tables.

The local verifier activates checks from the gate registry, validates evidence paths/hashes and checks recorded snapshot freshness for implementation/verification/release evidence. It cannot establish understanding, truthful notes, legal compliance or subjective quality. Human or independent reviewer acceptance is required where applicable. Use `run` to capture an authorised test command and exit code; distinguish that from manually recorded evidence. Do not label a mock as a real integration.

At session start, recover scope and authority; check actual source and Git state; compare framework version and relevant evidence; load the active phase and standards. If scope/risk changes, reopen affected gates and reassess tests. Changes to the objective, scope, execution mode, target or authority stale previous records; changes to criteria or risk flags stale planning and later records; risk or flag changes also stale INIT-02 and research records. Use one state writer at a time. A changed implementation invalidates affected evidence; preserve history where useful. Do not discard a real blocker because a different agent resumes work.

Statuses: pending/unverified, passed, failed, blocked, not applicable with explicit rationale when conditional. Optional improvement is a separate backlog, not a mandatory pass. A gate failure stops dependent progression, not safe discovery, investigation, corrections or independent work. Manual fallback must clearly label enforcement as advisory.

**END OF CARD**
