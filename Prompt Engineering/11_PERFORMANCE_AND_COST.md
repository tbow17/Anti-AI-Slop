# 11 — Performance, resource efficiency and operating costs

**Objective:** Eliminate wasted time, tokens, compute and money without reducing the verified quality standard.

## Mandatory rules
- **PERF-001 — Resource awareness.** Consider development time, AI tokens, compute, maintenance and long-term costs throughout planning and implementation. Save resources by reducing wasted work, not skipping necessary research or tests.
- **PERF-002 — Token efficiency.** Recycle verified components, consult existing knowledge, use the system registry, make targeted edits, maintain concise handovers, avoid repeated unsuccessful attempts and preserve working systems. Never invent token consumption or savings; report unavailable measurements as unavailable.
- **PERF-003 — Targets.** Establish appropriate measurable performance and resource targets before implementation, using confirmed use cases and expected scale. Do not impose generic numerical targets without justification or assume demand.
- **PERF-004 — Measurement.** Measure applicable loading/interaction latency, processing or request times, database queries, memory, network traffic, bundle size and infrastructure use under documented conditions. Distinguish local or synthetic tests from real-world measurements.
- **PERF-005 — Optimisation.** Locate bottlenecks before changing code; measure before and after relevant optimisations. Avoid premature optimisation, speculation and complexity without evidence. Preserve functionality and run regression tests.
- **PERF-006 — Total cost.** Evaluate build, hosting, storage, bandwidth, external services, maintenance, usage charges, scaling, export and migration costs. Record estimates with assumptions, date, sources and uncertainties; do not describe estimated costs as verified bills.
- **PERF-007 — Selection order.** Investigate existing resources, suitable maintained open-source solutions, suitable free tiers, low-cost paid services and premium services where justified. Compare total cost, reliability, security, maintenance and lock-in; free is not automatically best.
- **PERF-008 — Spending authority.** Do not add new paid services, subscriptions, chargeable resources or exceed approved spend without owner approval. Identify usage limits, free-tier expiry and potential unexpected charges before adoption.
- **PERF-009 — Proportional infrastructure.** Build for confirmed requirements with reasonable expansion options. Avoid speculative large-scale infrastructure and unnecessary databases or external services. Record capacity assumptions as proposed scenarios, not facts, and obtain confirmation where they materially affect decisions.
- **PERF-010 — Efficient processing.** Avoid duplicated work, unnecessary requests, excessive polling and inefficient integrations. Use caching, batching or other methods when evidence and consistency requirements support them.
- **PERF-011 — Review.** At significant milestones record relevant measured performance, resource use, costs, recycled components, new dependencies and improvements. Investigate unmet agreed criteria.
- **PERF-012 — Quality protection.** Never trade away mandatory security, reliability, data integrity, accessibility, functionality or 10/10 quality for speed, tokens or money. If the required standard cannot be met within budget or tools, report a blocker and request a decision, not a silent compromise.

## Verification and failure procedure
Compare actual measurements against pre-agreed criteria and verify estimates against available sources. Investigate material bottlenecks, excessive resources or budget risks. Record improvements and limitations; never claim optimisation or cost savings without evidence.
