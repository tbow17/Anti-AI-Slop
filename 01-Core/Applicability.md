# Universal applicability and risk

No project-type profiles. Classify the characteristics of the current change and the consequences of error. Reassess at every material scope or dependency change. Record yes/no/unknown for each trigger and a factual rationale; unknown activates protective requirements until resolved. Use the gate registry as a minimum, add project-specific acceptance obligations and consult any relevant standard not captured by the registry.

| Characteristic | Triggered focus |
| --- | --- |
| Significant implementation or structural change | Architecture, code quality, independent review |
| User interface or human-facing interaction | Design and UX, accessibility, rendered/interaction checks |
| Persistent or business-critical data | Ownership, validation, schema, backup/recovery as appropriate |
| Personal/sensitive information | Privacy, threat assessment, retention and authorised handling |
| Accounts or permissions | Identity, authentication, authorisation and abuse testing |
| Payments or financial consequences | Authoritative amounts, external integration, transaction integrity, commercial authority |
| External service or network integration | Contracts, failure modes, secrets, actual authorised testing |
| Existing system or defect repair | Regression, compatibility, preserve unrelated changes |
| Resource/performance risk | Measured budgets and workload tests |
| Release or live environment | Operations, release authority, recovery and live checks |
| Safety-critical, regulated, high-impact or difficult-to-reverse action | Enhanced specialist review and accountable acceptance; local automation alone insufficient |

Risk is **routine**, **standard**, **consequential** or **critical**, with a concise reason. A trivial reversible change can use a narrow acceptance check and abbreviated research; do not create irrelevant records. A payment boundary, sensitive data, privilege, irreversible action or serious operational impact requires at least consequential assurance for that boundary. Critical work requires competent independent specialist/human assessment where necessary. Escalate for material uncertainty, rather than averaging away risk. Reduce administration by consolidating evidence, never by removing a necessary protection.

**END OF CARD**
