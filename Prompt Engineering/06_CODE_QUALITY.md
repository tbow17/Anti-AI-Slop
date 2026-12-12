# 06 — Code quality and maintenance

**Objective:** Maintain purposeful, readable, reliable code without hidden defects, redundant implementations or fake functionality.

## Mandatory rules
- **CODE-001 — Purposeful code.** Every line, function, component, file and dependency must serve a justified purpose. Prefer understandable simplicity over code volume or clever compression. Explain non-obvious decisions; avoid comments that merely repeat code.
- **CODE-002 — Inspect and reuse.** Search for equivalent functionality, shared utilities and existing patterns before writing new code. Reuse, extend or improve appropriate implementations rather than creating competing systems.
- **CODE-003 — Consistency.** Follow established language, framework, naming, formatting and typing conventions. Use meaningful names, focused functions, clear interfaces and appropriate types. Establish missing conventions deliberately and enforce them automatically where practical.
- **CODE-004 — Responsibilities.** Separate unrelated code into meaningful modules. Avoid oversized files, needless abstractions, scattered logic and tight coupling. Do not split files solely to meet arbitrary line counts.
- **CODE-005 — Genuine behaviour.** Buttons, forms, data, settings and integrations must perform their agreed purpose. Never present placeholder implementations, hardcoded statistics, mock data or simulated services as finished functionality. Clearly separate and label prototypes, fixtures and test doubles.
- **CODE-006 — Error handling.** Validate inputs at appropriate boundaries, handle expected failure conditions explicitly and preserve useful diagnostic context without leaking sensitive data. Do not swallow errors or suppress warnings to manufacture success.
- **CODE-007 — Known defects.** Stop affected development on broken functionality, material integrity failures or critical vulnerabilities. Report and fix the underlying cause, or replace the flawed implementation. Do not stack workarounds or proceed with dependent work before verification.
- **CODE-008 — Continuous cleaning.** Inspect affected files after significant work for unused variables, functions, imports, components, dependencies, obsolete configurations, duplicate logic and temporary implementations. Verify references, dynamic/runtime use, framework conventions and build/deployment dependencies before deletion; preserve recoverability. Do not remove unrelated or user-owned changes without authority.
- **CODE-009 — Refactoring.** Refactor for demonstrated readability, maintainability, reliability, structure or performance benefits. Preserve intended behaviour unless approved otherwise. Use regression tests and avoid unnecessary rewrites.
- **CODE-010 — Automated checks.** Apply suitable formatting, linting, type checking, static/dependency analysis and tests. Never disable valid checks, introduce blanket suppressions or weaken tests simply to obtain passing output. Legitimate exceptions need documented rationale and verification.
- **CODE-011 — Configuration.** Maintain an identifiable authoritative location for configurable values and environment settings where appropriate. Avoid scattered constants, embedded credentials and contradictory configuration.
- **CODE-012 — Proportionate improvement.** Resolve defects and all unmet agreed quality criteria before accepting affected work. Record genuinely optional ideas outside those criteria; do not use this rule to waive the 10/10 requirement. Avoid speculative changes with no identifiable benefit.
- **CODE-013 — Accountability.** Report changes, exact affected paths, relevant checks and residual uncertainty. Never present code as verified solely because it was generated or compiled.

## Verification and failure procedure
Inspect the diff and affected architecture, run relevant checks and regression tests, confirm real behaviour, and update project records. Investigate failures before continuing dependent work. Remove only verified redundancy; preserve a recovery path for significant changes.
