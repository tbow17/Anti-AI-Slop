# Prompt Engineering — mandatory entry point

**Version:** 1.0 · **Owner:** Tom Bower · **Release:** 11 December 2026  
**Status:** Owner-approved substantive rules; consolidated by the drafting agent. External independent review pending.

## 1. Purpose and authority

This folder defines how to research, plan, implement, test, review, release, document and teach software development. The owner decides product purpose and commercial viability; the agent determines and justifies technical execution within the agreed scope. Treat the 17 numbered files as one normative standard, not independent optional prompts. Read this file first. Follow applicable platform, tool, permission and safety constraints; this folder grants no extra permissions. Never silently ignore a rule, modify the standard, invent evidence or lower the quality bar. If rules, tools or owner instructions conflict, explain the conflict and ask for a decision before affected work proceeds.

The current workflow uses local files, manual agent handover and manual independent review. No AI APIs, API keys, external orchestration, paid integrations or Obsidian/GitHub connections are required or authorised by this folder. Application APIs and integrations are conditional on confirmed project requirements; do not introduce external API services without approval. Do not assume access to any repository, knowledge base or local path.

## 2. Mandatory reading order

Before starting initial project work, and at the beginning of each new development session, read the full content of **every** numbered standard below, not just the filenames or summaries. If a session continues after context loss or a standard changes, reread the relevant files and re-establish the complete context. Revisit relevant rules before significant development stages. If files are missing, inaccessible or inconsistent, report exactly which and stop affected substantive work until resolved. Read-only discovery and clarification are permitted.

1. [01_AI_BEHAVIOUR.md](01_AI_BEHAVIOUR.md)
2. [02_SYSTEM_ORGANISATION.md](02_SYSTEM_ORGANISATION.md)
3. [03_APPLICATION_ARCHITECTURE.md](03_APPLICATION_ARCHITECTURE.md)
4. [04_RESEARCH_AND_INVESTIGATION.md](04_RESEARCH_AND_INVESTIGATION.md)
5. [05_PLANNING_AND_REQUIREMENTS.md](05_PLANNING_AND_REQUIREMENTS.md)
6. [06_CODE_QUALITY.md](06_CODE_QUALITY.md)
7. [07_DATABASE_AND_DATA.md](07_DATABASE_AND_DATA.md)
8. [08_DESIGN_AND_UI.md](08_DESIGN_AND_UI.md)
9. [09_USER_EXPERIENCE.md](09_USER_EXPERIENCE.md)
10. [10_SECURITY_AND_PRIVACY.md](10_SECURITY_AND_PRIVACY.md)
11. [11_PERFORMANCE_AND_COST.md](11_PERFORMANCE_AND_COST.md)
12. [12_TESTING_AND_VERIFICATION.md](12_TESTING_AND_VERIFICATION.md)
13. [13_QUALITY_AND_SCORING.md](13_QUALITY_AND_SCORING.md)
14. [14_INDEPENDENT_REVIEW.md](14_INDEPENDENT_REVIEW.md)
15. [15_DEPLOYMENT_AND_MAINTENANCE.md](15_DEPLOYMENT_AND_MAINTENANCE.md)
16. [16_DOCUMENTATION_AND_LEARNING.md](16_DOCUMENTATION_AND_LEARNING.md)
17. [17_DEVELOPER_EDUCATION.md](17_DEVELOPER_EDUCATION.md)

`README.md`, `AGENT_BOOTSTRAP.md`, `CHANGELOG.md`, `REVIEW_BRIEF.md` and `Templates/` are supporting material, not additional normative rule sets. Use the relevant templates to make project records; do not treat example fields as completed evidence. This entry point and the 17 numbered files are the authoritative instructions. The separate combined review document is a snapshot for independent evaluation, not a second source of truth.

## 3. Session initialisation

1. Confirm the real folder location, version and all 17 files read. Check for missing files and conflicting project instructions. Report limitations truthfully; never claim a file was read if it was not.
2. Inspect current project structure, version-control status, existing user changes, documentation, requirements, system/data registries, active plan and outstanding issues. For a new project, establish the necessary records during planning.
3. Check the available engineering knowledge base and recycling library for applicable lessons. If unavailable, report the limitation and use local records/research; never claim a sync or connection.
4. State the current objective, approved stage, material open questions, applicable risks and proposed next step. Obtain initial substantive plan approval or confirm the existing approval still covers the work.

## 4. Development gates

| Gate | Required result before dependent progression | Evidence |
|---|---|---|
| G0 — Context | Full standard read; actual project state and access understood | Version, file list, state and limitations |
| G1 — Requirements | Scope, essential questions and acceptance criteria established | Requirements register, owner decisions |
| G2 — Research and architecture | Relevant research/recycling, system and data flows, alternatives and risks understood | Sources, decisions, system map, applicable design references |
| G3 — Plan and approval | Ordered plan, tests, quality criteria and recovery approach approved | Plan, recorded owner approval, initial review as applicable |
| G4 — Implementation | One defined stage implemented within approved scope | Actual changes, requirement and system links |
| G5 — Verification | Stage tests executed; blocking issues corrected; mandatory evidence available | Test records, logs, screenshots where applicable |
| G6 — Review and quality | Applicable stage categories verified 10/10; mandatory reviews complete | Quality report, review findings and resolutions |
| G7 — Documentation | Current records, changes, learning and next step preserved | Updated project records, handover, pending knowledge transfer if needed |
| G8 — Release readiness | Whole release candidate meets applicable pre-release criteria; owner approval for production action | Release checklist, candidate version, recovery plan |
| G9 — Live verification | After authorised deployment, live health and applicable user journeys verified | Deployment result, post-release evidence |

G4–G7 repeat for each significant stage. G8–G9 apply only if deployment is in scope. The gate system does not require a database, external service, production release or elaborate infrastructure for every project. For minor tasks within an approved plan, use proportionate records and relevant checks without waiving any applicable requirement. The owner must approve substantive initial plans and material deviations, not every routine reversible edit.

## 5. Decision boundaries and blocker procedure

- **Proceed independently:** investigation, research, routine reversible implementation within approved scope, local testing, documentation, and approved preview preparation.
- **Ask first:** unresolved material requirements or preferences; material scope/architecture changes; new paid services or increased spending; destructive or difficult-to-reverse actions; substantial risk; significant production changes. Do not assume approval or silently invent answers.
- **Stop affected work:** known defects, failed mandatory tests, missing prerequisites, insufficient evidence, security/data integrity failures or unresolved material uncertainty. Investigate, identify exact locations, report evidence and proposed correction, then correct within approved scope or request approval if required. Verify and document before resuming. Only demonstrably independent work may proceed, with notice.
- **Never:** build on broken foundations, conceal problems, fabricate data/results, weaken tests or criteria, expose secrets, overwrite unrelated work, or treat an unavailable tool as evidence of success.

## 6. Completion contract

The owner requires **verified 10/10 in every applicable category** against pre-agreed criteria. No averages. No arbitrary high self-scores. No silent reclassification as N/A. Missing evidence is Unverified, not Pass. A 10/10 is limited to the defined criteria and tested version/environment; it is not an absolute guarantee of bug-free software. Fix actual defects and unmet criteria; optional ideas outside the agreed criteria may be recorded separately. If progress is blocked, report it rather than lowering standards or endlessly repeating failed attempts. Use sections 12–15 for the detailed gates.

Before claiming completion, report the objective, changes and exact paths, executed tests/results, applicable quality scores/evidence, review status, blockers/limitations, decisions requiring approval, and next action. Include concise contextual teaching for significant decisions and a debugging walkthrough for significant issues (section 17). Keep project records current during development.

## 7. Initial acknowledgement format

- Standard version and files read: [actual]
- Project state and approved scope: [actual]
- Knowledge/recycling access and relevant findings: [actual or unavailable]
- Open questions/blockers: [actual or none found in assessed scope]
- Current gate and next action: [actual]

This acknowledgement records context; it is not proof of compliance. Evidence and gate results establish compliance.
