# Anti-AI-Slop V4

**Version 4.0.0** | Portable Agent Skill and engineering framework.

A model-independent, technology-independent engineering operating framework. It combines concise operating rules, contextual standards, resource discovery, deliberate design and evidence-based verification. It applies to any software task, scaling obligations by actual characteristics and consequences rather than preset project categories.

## Start

For a single-file version, give your assistant the [standalone SKILL.md](standalone/anti-ai-slop/SKILL.md) or use the [standalone skill ZIP](https://github.com/tbow17/Anti-AI-Slop/releases/download/V4.0.0/anti-ai-slop-standalone.zip) for custom-skill upload. It includes the workflow, design and verification guidance. Use the full package below for the verifier, specialist guidance and resource library.

Download the [V4 skill ZIP](https://github.com/tbow17/Anti-AI-Slop/releases/download/V4.0.0/anti-ai-slop-v4.0.0.zip) for this version. The [V3 skill ZIP](https://github.com/tbow17/Anti-AI-Slop/releases/download/v3.0.0/anti-ai-slop-v3.0.0.zip) remains available for pinned V3 projects. Upload a skill ZIP where your host supports custom skills, or make the extracted folder accessible and ask your agent to use [SKILL.md](SKILL.md). Follow the [installation guide](10-Installation/README.md) for supported setup paths.

Routine local changes use the skill card and a targeted check. Larger, uncertain or consequential work follows the [full workflow](START_HERE.md), with phase cards, project records and evidence gates. Pin the version for each project and keep the framework separate from application files and project records.

Use the [focused UI audit skill](standalone/anti-slop-audit/SKILL.md) when you only need a critique of an existing interface or its copy. For maintainers and host integrators, see the [context guide](CONTEXT-GUIDE.md) and [benchmark](BENCHMARKS.md).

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

`python Anti-AI-Slop/11-CLI/Commands/anti_ai_slop.py find "animated button" --compact --limit 3` returns three or fewer metadata leads. Use [manual routing](09-Resource-Router/Indexes/Quick-Index.md) without Python. No external resource is automatically executed.

## Working records

Use one project-local `.engineering/state.json` and evidence files. Keep secrets, personal data and restricted artefacts out. Separate canonical framework, project evidence and reusable knowledge. A significant change to scope, relevant code or dependencies may invalidate prior evidence. Record real results and preserve meaningful Git checkpoints. Commit state only if appropriate for the project's confidentiality rules; do not publish sensitive evidence.

## V4 additions

Start with [engineering workflow](02-Workflow/engineering-workflow.md) for consequential implementation or the [focused audit](02-Workflow/anti-slop-audit.md) for review. See the [V4 specification](V4-SPEC.md), [migration notes](MIGRATION.md) and [benchmark](BENCHMARKS.md) for implementation and measurement boundaries.

## Validation

See [test results](TEST-RESULTS.md) for local checks, context measurements and remaining host limits. The [V3 review](V3-REVIEW.md) documents prior usage evidence and findings from other skills. See the [changelog](CHANGELOG.md) and [migration guide](MIGRATION.md) when upgrading.
