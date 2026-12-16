# Anti-AI-Slop context benchmarks

These are local measurements of text that the framework can supply. A host can send different amounts of text on each request. The release's earlier measured instruction sizes remain in [TEST-RESULTS.md](TEST-RESULTS.md).

## Measured payloads

Windows with Python 3.15.2 and tiktoken 0.14.0. The script reads UTF-8 with LF line endings and sums tokens file by file. Compare the same groups under the same encoding.

| Input | Bytes | cl100k_base | o200k_base |
| --- | ---: | ---: | ---: |
| Root routine entry | 1,826 | 369 | 367 |
| Standalone engineering skill | 6,122 | 1,101 | 1,096 |
| Standalone UI audit | 1,260 | 235 | 232 |
| START_HERE plus all core files | 17,874 | 3,233 | 3,225 |
| Full workflow startup reads | 17,362 | 3,143 | 3,133 |
| Verification phase card | 1,435 | 285 | 285 |
| One TEST-01 pending status line | measured as text | 18 | 18 |
| Full startup and every phase card once | 26,009 | 4,786 | 4,771 |
| Complete Design System directory | 32,845 | 6,088 | 6,053 |

The full-cycle row includes Release and excludes contextual standards, resource results and project evidence. An individual built-in gate status line used 14–42 tokens. The number covers the printed line. Evidence collection, command logs and model work have separate costs. An initialised V4 project's compact local state pointer was 294 bytes. The portable handoff has a separate 400-token cap.

For historical comparison, under `o200k_base`, V2 draft.8 at `4b76c40` measured 3,147 tokens for full startup and 4,715 including all phase cards. V3.0.0 at `dec9a09` measured 3,042 and 4,610. V4 adds the intent, design and behavioral routes to full workflow guidance. It leaves routine entry size effectively unchanged.

Run from the framework root in an environment with optional tiktoken installed. The verifier's standard workflow and the skills still have no tokenizer dependency.

```sh
python 06-Verification/Checks/verify.py benchmark --encoding cl100k_base
python 06-Verification/Checks/verify.py benchmark --encoding o200k_base --root /path/to/older/checkout
```

## Measure cost and quality in a host

1. Pin the framework revision, model, host, tools and settings. Run identical routine, full and interrupted/recovery fixtures across V2, V3 and a no-skill control. Use isolated repeat runs and keep resource access and acceptance criteria constant. Record task outcome, regressions, false completion claims, rework and elapsed time.
2. Collect per-turn provider counters for total input, cache reads, cache writes and output where available. Normalize the provider's counters so total input includes all input processed, including reads and writes. Report **cached input share** as total cache-read tokens divided by total input across the run. Report **fresh input share** as total non-cache-read input divided by total input. Report request-level hit rate separately as eligible requests with a cache read divided by eligible requests with telemetry. Leave unavailable counters unmeasured.
3. On a host that controls prompt assembly, compare an unchanged core plus appended phase cards against updating an earlier prompt block. Include a cold start, phase transition and recovery. Keep content and task constant where possible. Record observed cache hits and misses. Provider rules and cache lifetimes vary. [Context guide](CONTEXT-GUIDE.md)
4. Compare verified output quality and time spent correcting failures alongside tokens. Publish failures and incomplete runs. The break-even point is where measured rework savings outweigh measured workflow overhead at comparable quality.

### React reference task

The [React form fixture](11-CLI/Benchmarks/react-form-fixture.md) was staged in two fresh read-only Codex CLI sessions. Both attempts ended without a model result or provider usage after producing no session events. The following figures count only the staged prompt text, including the skill and its introduction where applicable.

| Reference input | cl100k_base | o200k_base | Provider input, output and cache telemetry |
| --- | ---: | ---: | --- |
| Control prompt | 184 | 195 | Unavailable |
| Same prompt plus V4 standalone skill | 1,294 | 1,300 | Unavailable |

| Task size | End-to-end token difference | Rework savings and break-even |
| --- | --- | --- |
| Small | Unmeasured | Unmeasured |
| Medium | Unmeasured | Unmeasured |
| Large | Unmeasured | Unmeasured |

Whole-session token cost, provider cache hits, break-even and model-specific benefits remain unmeasured. The static counts exclude host overhead.

## Known misses and limits

- A V3 browser smoke assertion passed while the Details link left Overview marked current. The branch now tests both URL and `aria-current` at mobile and desktop widths. This is a reproduced example defect and regression, with no inference about general UI quality.
- The published V2/V3 Python trial is one paired task. Both runs passed the same tests. V3 needed fewer framework reads and did not create a new state record in that trial. The checkout trial covered planning, with integration evidence unavailable. [Published test results](TEST-RESULTS.md)
