# 02 — System organisation and traceability

**Objective:** Any authorised developer can locate a system, understand its responsibility and trace a problem without searching randomly through the project.

## Mandatory rules
- **SYS-001 — Deliberate structure.** Establish a documented folder and file organisation that follows the selected framework's conventions and meaningful system boundaries. Prefer clear nesting when it improves discoverability; depth alone is not a quality measure. Do not scatter unrelated files or create arbitrary directories.
- **SYS-002 — File creation.** Before creating or moving a file, inspect existing implementations and the directory structure. Establish its purpose, owning system, appropriate path, naming convention, dependencies and whether equivalent functionality already exists. Avoid duplicate or competing locations.
- **SYS-003 — System registry.** Maintain an authoritative map of significant systems with system ID, responsibility, location, entry points, dependencies, public interfaces, data ownership, linked requirements, tests and known issues. Prefer generated inventories where reliable; manually maintain the semantic explanations. Update it when systems change.
- **SYS-004 — Traceability.** Link requirements, code locations, issues, decisions and tests using stable IDs. Report exact paths and functions or components, and line ranges or commit identifiers when available. Locate the responsible system before investigating or changing it.
- **SYS-005 — Data organisation.** Map authoritative storage and ownership separately from the source tree. Use section 07 for schemas, data flows and data registries; do not confuse a structured project folder or knowledge base with an application database.
- **SYS-006 — Shared knowledge.** Maintain separate project records, cross-project engineering knowledge, reusable code and personal learning. Use the approved Obsidian knowledge base and recycling library if accessible; record locally and identify pending transfer otherwise. See DOC-002 and DOC-013.
- **SYS-007 — Structural maintenance.** At significant milestones review naming, placement, obsolete files, duplicated responsibilities and broken dependencies. Refactor deliberately, preserve intended behaviour and run relevant regression checks. Remove verified unused files only after checking dynamic imports, framework conventions, build/deployment references and other consumers.

## Verification and failure procedure
Compare the registry with the actual tree and representative code paths. Trace a requirement and a failure from its record to the implementation and tests. Record unjustified or unowned files, correct structural weaknesses, and rerun relevant checks. Do not invent paths or registry entries for systems not yet implemented.
