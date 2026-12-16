# Context, caching and model fit

Keep the framework revision and the order of shared instructions stable through a project. Where you assemble prompts, put fixed host instructions and stable tool definitions first. Put the approved Anti-AI-Slop core before changing project context. Append the current phase card, evidence and recovery pointer through later messages or tool results. Reopening a gate changes project state. It need not rewrite earlier instructions.

`python 11-CLI/Commands/anti_ai_slop.py stable-prefix` emits the manifest-verified version, priority card and core in a fixed byte order. Use it only when you control prompt assembly for the full workflow. Native skill hosts can manage placement themselves. The command does not manage a provider cache. Compare with a saved block using `stable-prefix --against PATH`. Identical local bytes help only if the rendered host prefix, model, namespace and provider eligibility also match. Check the provider's usage response. [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) · [Claude prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Gemini context caching](https://ai.google.dev/gemini-api/docs/caching)

## Adapt guidance to observed needs

- **Routine:** start with the entry instructions, affected code and one targeted check. For an existing UI review, the [audit skill](standalone/anti-slop-audit/SKILL.md) covers critique only.
- **Full:** add the current phase and triggered standards. Read resource metadata first, then the relevant excerpt or entry. Use one evidence pointer per material claim where practical.
- **Guided:** if an agent misses an obligation or cannot use a tool, add a local example or explicit acceptance check for that decision. Preserve the underlying safeguards and avoid repeating the entire framework. Verify the effect on the same task before turning this into a host default.

Run `doctor` to catch mismatched machine-readable gate IDs, phases, triggers and delivery definitions. Review Markdown priorities and apparent contradictions when editing the texts. The structural checks do not interpret prose.

These are instruction-density choices driven by task and observed behavior. Model names alone do not select the workflow. There is no task-wide hard token ceiling that can safely replace a required check. Teams can set a soft budget for optional reference reads and track actual usage using the [benchmark protocol](BENCHMARKS.md).

## Recover after context loss

Load the [recovery pointer schema](06-Verification/Schemas/recovery.schema.json) only when integrating the verifier. `recovery --project PATH` prints a compact, read-only pointer with a 2 KiB ceiling, including a count of blockers and up to five unresolved checks through the active phase. If the total is higher than the displayed list, inspect `status` and the canonical state. Reconcile the source and material blockers before proceeding. The export omits free-text scope, authority, blocker text and evidence. Review it before sharing, since project-defined check IDs can still reveal context.

When saved state is unavailable, reconstruct a short handoff from the user request, current source and actual test evidence. Label it re-derived, include the next safe action, and verify authority and missing blockers before dependent work. Keep changing handoff content after the stable block.
