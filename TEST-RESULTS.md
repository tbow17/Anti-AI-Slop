# 4.0.0

Windows with Python 3.15.2 and Chromium 159.0.8154.59. **41 verifier tests passed**, **27 CLI/package tests passed**, and **34 Chromium previews passed**. The existing symlink privilege test was skipped. The V4 tests cover exact prefix matching, capped recovery, literal conflict findings, evidence freshness and dependency cycles. Responsive navigation also reached Details with JavaScript disabled without announcing an incorrect current location.

The [benchmark](BENCHMARKS.md) covers two tokenizer encodings and documents the React reference attempt. Provider usage and multi-turn cache behavior remain unverified. The [original proposal](V4-SPEC.md) contains targets and hypotheses. Consult the implemented commands and recorded results for verified behavior.

# 3.0.0 — 16 December 2026

## Windows validation

- Python 3.15.2, standard-library suites. Verifier **35 passed, 1 skipped**. CLI and package **25 passed**, including the draft.7 and draft.8 resource routing tests, compact ranking and tamper rejection. Windows symlink creation was unavailable (error 1314).
- Chromium via Chrome 159.0.8154.59 and Playwright 1.66.0. **34 component previews passed** at 320, 390, 768 and 1440 px. This covers local previews and their existing smoke assertions.
- The installed copy passed manifest validation, discovery metadata validation and the Codex skill validator. `doctor` checked all **254 indexed entries**. Integrity verifies package bytes. Index validation covers metadata and local paths.

## Token measurements

Counts use tiktoken 0.14.0 with `o200k_base`, summing each instruction file separately. V2 baseline is draft.8 at `4b76c40`. Startup includes the entry, version and initial core cards before the first phase. CLI figures count stdout only.

| Context supplied | Before | After | Reduction |
| --- | ---: | ---: | ---: |
| Startup for a routine local change | 3,147 | 367 | 88% |
| Full workflow startup | 3,147 | 3,042 | 3% |
| Three resource results, summed across three queries | 407 | 244 | 40% |

Search queries were `primary action button`, `accessibility manual` and `dropdown menu morph`, each with `--limit 3`. The comparison uses normal output and the opt-in compact output. These are instruction and output sizes. Provider billing, cached tokens, end-to-end tool context and total task usage remain unmeasured.

## Independent forward tests

- V2 draft.8, same Python bug in a fresh session: the agent reproduced the same failure and passed both existing tests. The source change was limited to the same function. It reported consulting 31 framework files including excerpts and created a state file and three evidence files to complete the gated workflow.
- V3, small Python bug: the agent read only `SKILL.md`, reproduced the assertion failure, changed only the affected function and passed both existing tests. No verifier state was created.
- V3, checkout planning: the agent chose the full workflow, loaded applicable interface, financial and release checks, and kept launch readiness blocked with no checkout source or authorised payment test environment. This was a planning test.

App upload, implicit discovery, long-session behavior, macOS, Firefox and WebKit remain unverified for V3. The trials establish observed behavior on these prompts. See [V3 review and evaluation](V3-REVIEW.md) for a broader comparison protocol.

# Draft.8 update — 13 December 2026

Seven external motion/media references added. Upstream repository metadata, duplicate IDs/URLs, new local paths, equivalent search ranking and updated manifest hashes checked. Python regression added, not executed in the connector environment. No upstream runtime, browser, security or licence audit claimed. Prior tests below retain their original scope.

# Draft.7 update — 13 December 2026

Added 20 implementation recipes, not runnable previews. Index metadata, target paths, catalogue links, search ranking (equivalent JavaScript implementation) and manifest hashes checked during the repository update. A Python routing regression test is included but was not executed in the connector environment. No new browser or app tests claimed; the historical Draft.6 audit below remains applicable to its original scope.

# Draft.6 reliability audit — 12 December 2026

## Scope

Anti-AI-Slop is a file-based skill and engineering framework, not a website. The standalone gallery demo and its demo-only test are removed. The design guidance, resource bank and individual reusable frontend examples remain optional, with visual checks activated only for work with a visual interface. All eleven systems and 227 indexed resources are retained. Prior drafts are preserved separately.

## Changes and regression evidence

| Finding | Correction and test |
| --- | --- |
| Design phase loaded UI guidance even for non-visual work | Explicitly route technical design only unless interface characteristics apply; confirm UI gates are inactive on a real local non-visual trial. |
| Risk changes left discovery records current | Risk signatures now invalidate INIT-02 and discovery evidence; regression exercises new dependency. |
| A consequential/critical risk label could avoid review when all flags were false | Consequential/critical activates independent review; critical activates specialist/authority review. |
| Source under a folder called build, dist or coverage could be excluded | Include these folders conservatively; regression changes build/source.py. |
| Evidence could refer to a symlink, and changes to source links were ignored | Reject linked evidence; hash link destinations without following them. External target contents still require explicit checks. |
| State accepted malformed list fields or retained retired criterion records when reopened | Validate object and list fields; archive retired records on reopen. |
| Search could run on a modified package; external URLs were not structurally checked | Validate package before CLI search; validate HTTPS reference metadata and reject linked local resources. |
| Previously recorded delivery label could mislead after changes | Status warns if current target and recorded gates do not support the label. The label is not certification. |
| Changes to the framework while a command runs were not rechecked | Check integrity again before attaching command evidence. |
| Browser tests were hardwired to Chromium | Select an installed browser using AAS_BROWSER; no automatic installation or silent pass. |
| Installation acceptance emphasised a frontend demo | Make a non-visual test the primary app acceptance exercise. Check package metadata, portable names, fresh-copy update and preservation of existing files locally. |

## Executed checks

Local Linux, Python 3.13, Chromium 144.0.7559.96. Original package extracted to a fresh directory; tests run against the updated implementation.

- `python -m unittest discover -s 06-Verification/Tests -v` — **36/36 passed**.
- `python -m unittest discover -s 11-CLI/Tests -v` — **22/22 passed** (including fresh installation/update, tamper detection, resource index, explicit Markdown links, entry point, SVG syntax and schema checks).
- `CHROMIUM_PATH=/usr/bin/chromium CHROMIUM_NO_SANDBOX=1 python 08-Frontend-Library/Tests/smoke_browser.py` — **34/34 individual component previews passed**, across 320, 390, 768 and 1440 px with component-specific interaction tests. External HTTP(S) is blocked. This is not full accessibility or visual certification.
- `python 11-CLI/Commands/anti_ai_slop.py doctor` — local manifest and **227 resource entries** checked, including **99 external URL records** for structure, not live availability or licence clearance.

**92 automated unit/package/component checks passed.** Separately, a manually orchestrated non-visual local Python word-count project exercised real acceptance tests (five passed after an initial failing test run), initialisation rejection, resource routing, phase progression, saved-state recovery, inactive UI gates and rejection after an intentional source regression. This trial is evidence of local mechanics only, not an independent agent-compliance experiment. Original trial logs and the trial driver are in the separate audit evidence archive, not in the skill.

## Remaining verification and explicit limits

- Firefox and WebKit: attempted execution; installed binaries were absent, so no result can be claimed. The optional test runner now supports them when installed.
- Windows/macOS: portable filename, copy and path tests passed locally; actual OS execution remains unverified.
- Actual app skill upload, automatic discovery, long-session compliance and host persistence: not available to test here. Use the host-specific acceptance checklist. Official Agent Skills format and current Claude/OpenAI skill documentation were checked on 12 December 2026; that is not an actual host install test.
- All external references: URL structure/local metadata validated; individual live availability, licences, supply-chain safety and fitness remain candidate-by-candidate checks before use. No external executable code imported or approved.
- Independent assessment, controlled V1/baseline comparison, token savings and assistive-technology/browser coverage remain unverified. Core and skill entry text are unchanged; no host token usage is claimed.
- The verifier validates recorded evidence metadata and local snapshots, not evidence truth, model understanding, external runtime state or arbitrary agent tool calls. Do not interpret a gate or this audit as certification.

The framework is a **locally validated review candidate**, not a universally verified release. No GitHub or production changes performed.
