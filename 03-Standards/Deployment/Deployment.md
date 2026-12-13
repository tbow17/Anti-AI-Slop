# Release, deployment and maintenance

**Trigger:** packaging, external distribution, deployment, live operations or recovery.

- DEP-01: identify target delivery state and release prerequisites early. Define build/configuration/environment, dependencies, real business facts, support/ownership, data migration and recovery where relevant. Never conflate local implementation with launch readiness.
- DEP-02: keep meaningful recoverable history, reproducible build and release instructions; check exact release contents, version, dependencies and sensitive files. Verify required criteria on the actual candidate. Use appropriate protected integration checks where authorised.
- DEP-03: obtain specific permission for significant production changes, public deployment, expenditure or destructive actions. Define environment, rollout, rollback, monitoring and recovery. A passing gate is not approval. Do not deploy automatically.
- DEP-04: for real commerce/operations, confirm authorised payment/service configuration, real catalogue and policies, applicable legal/operational prerequisites, fulfilment/support and data handling as relevant; seek qualified owner/specialist confirmation rather than inventing them.
- DEP-05: after authorised deployment verify actual revision, health, critical workflows, integrations and monitoring where appropriate. If failure, contain, communicate, investigate and recover within authority. No claim of live success until actual checks pass.
- DEP-06: document operation, maintenance, incident response and recovery proportional to impact. Establish ownership for ongoing duties; do not promise monitoring or maintenance unless actually arranged. Preserve lessons and verify improvements.

Evidence: build/release records, prerequisite checklist, permission record and post-release evidence where applicable.

**END OF STANDARD**
