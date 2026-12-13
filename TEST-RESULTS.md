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
