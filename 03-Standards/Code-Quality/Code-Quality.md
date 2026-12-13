# Implementation and code quality

**Trigger:** any code change. Scale depth to impact.

- CODE-01: understand existing implementation and requirements; avoid duplicated or unused functions, unexplained dependencies and speculative features. Follow language/framework conventions and maintain readable, formatted source. Generated/minified output is distinct from maintained source.
- CODE-02: separate responsibilities, meaningful names, narrow interfaces, explicit failure handling and appropriately scoped comments. Avoid magic values, brittle selectors and hidden side effects. Use typed or validated contracts as appropriate.
- CODE-03: keep configuration authoritative, environment-specific, documented and secret-free in version control. Do not embed secrets or fabricated content. A control or interface must do what it claims; label prototypes/simulation visibly.
- CODE-04: investigate root causes before workarounds. Add a targeted regression test, demonstrate failure on old behaviour when practical, fix, rerun relevant tests. Never weaken assertions to pass. Record any inability to reproduce old behaviour.
- CODE-05: use ecosystem formatter, linter, type/static checks and build checks where appropriate. Avoid installing unrelated tooling without authority. Review diffs and preserve user changes. Delete only after verifying dynamic imports, configuration, build/deployment references, data and runtime consumers; use recoverable changes.
- CODE-06: retain reproducible test scripts and meaningful Git checkpoints; separate generated output and source. Record limitations and verification scope.

Evidence: diff, relevant checks, tests and rationale for important choices.

**END OF STANDARD**
