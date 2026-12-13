# Anti-AI-Slop — V2

**Version:** 2.0.0-draft.8 | Review candidate, not a validated production standard.

A model-independent, technology-independent engineering operating framework. It combines concise operating rules, contextual standards, resource discovery, deliberate design and evidence-based verification. It applies to any software task, scaling obligations by actual characteristics and consequences rather than preset project categories.

## Start

**App users:** upload the skill ZIP where custom skills are supported; otherwise use the accessible-file fallback. See [installation](10-Installation/README.md). The universal [SKILL.md](SKILL.md) activates the framework without vendor-specific instructions.

Read [START_HERE.md](START_HERE.md). Keep the entire framework available to the agent and separate from application files and project records. The framework is read-only during a project. For a local workspace, place this directory at `Anti-AI-Slop/` in the project root or use a separate accessible path. Pin its version; do not silently update a project mid-task. Explicitly ask the agent to read the entry point at each new session. There are no model-specific files or mandatory AI APIs.

## Structure

| Folder | Responsibility |
| --- | --- |
| 01-Core | Always-active rules, authority, applicability and recovery |
| 02-Workflow | Short phase cards and stage transitions |
| 03-Standards | Detailed engineering guidance, loaded when triggered |
| 04-Resource-Bank | Indexed skills, websites, tools, templates and reusable knowledge |
| 05-Design-System | Expanded contextual design guidance and anti-slop audit |
| 06-Verification | Gate definitions, schemas, local CLI, tests and independent review |
| 07-Learning | Proportionate teaching, knowledge transfer and optional external systems |
| 08-Frontend-Library | Optional reusable component examples, assets and external references; no standalone frontend |
| 09-Resource-Router | Local metadata search and manual routing |
| 10-Installation | App-first skill package, manual setup and optional safe local copy |
| 11-CLI | Optional local search, integrity and verifier commands |

## Local quick start (Python 3.10+; standard library only)

Run from the project root, assuming the framework folder is named `Anti-AI-Slop`:

```sh
python Anti-AI-Slop/06-Verification/Checks/verify.py integrity
python Anti-AI-Slop/06-Verification/Checks/verify.py init --project .
python Anti-AI-Slop/06-Verification/Checks/verify.py status --project .
```

See [verification usage](06-Verification/README.md) for configuration, risk activation, evidence, gates and testing. The CLI records and validates evidence; it does not control arbitrary agent tool calls, prove understanding, or independently certify a release. Without local Python, use the manual fallback. No hooks, CI, packages, external services or deployment are automatically installed.

## Resource search (optional)

`python Anti-AI-Slop/11-CLI/Commands/anti_ai_slop.py find "animated button"` returns a short metadata shortlist. Use [manual routing](09-Resource-Router/Indexes/Quick-Index.md) without Python. No external resource is automatically executed.

## Working records

Use one project-local `.engineering/state.json` and evidence files. Keep secrets, personal data and restricted artefacts out. Separate canonical framework, project evidence and reusable knowledge. A significant change to scope, relevant code or dependencies may invalidate prior evidence. Record real results and preserve meaningful Git checkpoints. Commit state only if appropriate for the project's confidentiality rules; do not publish sensitive evidence.

## Review status

The core, workflow, standards and initial local verification tooling are implemented as a V2 review candidate. The design and resource libraries are expanded draft material, not a complete curated collection. Owner-specific visual preferences are integrated in `05-Design-System/UI/Owner-Preferences.md`. The framework's effect on agent compliance and product quality remains unproven. V1 should be retained unchanged in version history. Read [MIGRATION.md](MIGRATION.md) and [CHANGELOG.md](CHANGELOG.md) before adopting.

## Verification and motion expansion

See [TEST-RESULTS.md](TEST-RESULTS.md) for local validation, a non-visual acceptance trial and remaining host-specific limitations. This is a file-based skill, not a website. UI resources are optional and only loaded for relevant work. Draft.7 adds 20 individually indexed high-craft motion recipes, with no change to the core.

Draft.8 adds seven optional external motion/media project references and short adoption cards. No new dependencies, mandatory instructions or automatically installed integrations.
