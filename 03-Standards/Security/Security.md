# Security and privacy

**Trigger:** all work has baseline secret/input protections; expanded assessment for network exposure, sensitive data, permissions, payments, external integrations or high impact.

- SEC-01: identify assets, actors, trust boundaries, entry points, plausible misuse and impact before material implementation. Choose proportionate controls, not generic checklists. Consult applicable authoritative security guidance and specialist reviewers where warranted.
- SEC-02: minimise privileges and data; validate inputs server-side or at the real trust boundary, encode/escape outputs for context, use parameterised queries, safe file/path handling and safe defaults. Handle errors without leaking secrets or private details.
- SEC-03: keep credentials out of source, logs, screenshots and review packets. Use authorised secret storage; never print secret values. Review dependencies, provenance and vulnerabilities; pin versions where appropriate. Respect access boundaries and avoid unapproved integrations.
- SEC-04: for authentication/authorisation, check identity, session expiry, privilege separation and object-level access on every protected action. Consider abuse, rate limits, CSRF, injection, SSRF, XSS and security headers when relevant; avoid claims of comprehensive security from one scanner.
- SEC-05: for personal data identify collection purpose, minimisation, retention, disclosure, deletion and lawful/authorised handling. Obtain actual business/legal confirmation where needed. Do not generate fake compliance. For payments use trusted provider and authoritative amounts, verify signed events/idempotency and failure/reconciliation as applicable.
- SEC-06: test positive and negative cases in authorised environments; record scope and remaining risks. Stop affected work on material exposure, contain within authority, investigate and reverify fixes. Do not expose vulnerable live systems for testing.

Evidence: concise threat model, controls and test results, privacy/authority decisions where relevant.

**END OF STANDARD**
