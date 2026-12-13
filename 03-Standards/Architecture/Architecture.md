# Architecture and system organisation

**Trigger:** new or changed system, interface, significant feature, dependency or structural refactor.

- ARC-01: identify boundaries, ownership, entry points, public interfaces, data flows, dependencies, failure modes and operational constraints before material implementation. Compare meaningful alternatives and choose the simplest justified option. Avoid premature abstractions, unnecessary services or scope expansion.
- ARC-02: inspect existing files before creating/moving them. Follow ecosystem conventions; meaningful folders and naming over arbitrary depth. Map significant systems to locations, responsibilities, consumers, data owners, requirements and tests. Generate factual inventories where practical and add semantic explanations only as needed.
- ARC-03: define interfaces, contracts, validation, version compatibility, error behaviour and recovery. Prefer clear dependency direction; prevent circular dependencies and hidden coupling. Keep authoritative data separate from presentation and duplicated caches.
- ARC-04: plan change ownership and integration when work is parallel. Use isolated work areas or clear nonoverlapping paths, review diffs and reconcile before integration. Preserve unrelated edits. Do not claim multiple reviewers if not independently executed.
- ARC-05: verify build and actual boundaries; assess migration, rollback and regression risk before replacing or deleting components. Check dynamic references and deployment consumers, not only static search.

Evidence: architecture/decision record, system map or concise boundary sketch, interface tests where applicable.

**END OF STANDARD**
