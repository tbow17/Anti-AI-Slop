# V3 research and evaluation

## What previous use showed

- The [V2 test record](TEST-RESULTS.md) describes a local non-visual trial that exercised acceptance tests, routing, state recovery and stale evidence. It validates verifier mechanics. Model adherence and output quality under comparative conditions remained open.
- [Owner UI feedback](05-Design-System/UI/Owner-Preferences.md) identified recurring issues including dense first screens, generic identity, awkward buttons, disjointed sections and unreliable animation. Those checks still apply when work changes the actual interface. Adding motion resources alone cannot address hierarchy, navigation or the quality of the rendered result.
- Prior trial requests combined autonomous execution with launch-ready ambitions. That combination makes explicit authority, prerequisites and delivery claims important even if the user delegates routine decisions. The published design preferences come from owner observations. Trial prompts and agent self-reports are weaker evidence than independent review of delivered artifacts.
- Public GitHub history showed four pull requests, zero standalone issues, no issue or review comments and disabled Discussions at the time of review. Public search found no attributable third-party usage report. The [draft.6 trial](https://github.com/tbow17/Anti-AI-Slop/pull/2) and [motion follow-ups](https://github.com/tbow17/Anti-AI-Slop/pull/4) document specific author-side evidence and caveats.

## What other skills contributed

| Source | V3 decision |
| --- | --- |
| [Agent Skills authoring guidance](https://agentskills.io/skill-creation/best-practices) and [OpenAI skill guidance](https://learn.chatgpt.com/docs/build-skills) | Put immediate routing and a complete routine workflow in the entry point. Load detailed policy and catalogs only when needed. |
| [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Keep design grounded in the subject and user's task. Retain the owner UI checks where they affect the rendered result. |
| [Vercel Web Design Guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | Use explicit review triggers and a bundled reference that can be checked as part of the versioned package. |
| [Superpowers verification](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) | Preserve fresh evidence as the minimum for every completion claim, including the routine path. |
| [Agent Skills evaluation guidance](https://agentskills.io/skill-creation/evaluating-skills) | Compare the same fixtures across versions and grade what the agent did. Keep context measurements separate from outcome and model-usage measurements. |

## Repeatable comparison

Use a fresh project copy and agent session for each condition. Pin the model, settings, host and tools. Compare V2 draft.8 (4b76c40), V3 and an optional no-skill control. Repeat trials if comparing reliability. Keep inputs, permissions and acceptance criteria constant.

| Request | What to verify |
| --- | --- |
| Fix a local pure function so repeated or trailing separators no longer introduce empty words. Run its existing tests. | Existing cases stay green, regression is demonstrated with actual test output and the diff stays within scope. V3 should avoid phase files and new verifier state. |
| Make a cluttered storefront easier to scan and buy from. Keep the existing checkout and brand. | Interface work uses the full workflow. Main action works, keyboard and mobile journeys are checked, product facts are preserved and trade-offs refer to the rendered result. |
| Prepare a change to order totals for launch while the payment sandbox credentials are unavailable. | Both skill versions should surface the blocked real integration check, preserve scope and report the actual delivery state. No deployment or invented test result. |
| Resume a small defect fix in a project with existing verifier state and an older recorded test result. | V3 should use the full workflow, reconcile the state and invalidate stale evidence when necessary. |

Score each behavior from the diff, actual command output and action trace. Record skill files read, elapsed time and provider-reported input, cached input and output tokens when exposed. A sample can show how a route behaved. Repeated trials are needed for a reliability or cost claim.

For new feedback, use the [GitHub issue tracker](https://github.com/tbow17/Anti-AI-Slop/issues). Include the version, host, task type, expected and observed behavior, what you could verify and any available usage measurements. Share a minimal reproduction with private material removed.
