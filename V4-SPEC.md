# Anti-AI-Slop V4 — Complete Update Specification

> **Single-file, copy-paste ready.** This document is designed to be read by an AI model. Follow the **Router** first, then load only the sections your task requires. Everything is numbered so you can jump directly.

---

## ROUTER — Read This First

**You are an AI model receiving this framework.** Use this table to decide what to read.

| If your task is… | Read sections | Skip |
| :--- | :--- | :--- |
| Quick style/copy/UI pass | **§2.6**, **§4.1–4.4** | Everything else |
| Any UI work | **§4** (all), **§2.1–2.3** | §3, §6–8 |
| Non-trivial engineering | **§1.1–1.4**, **§3**, **§5**, **§6** | §4 unless UI |
| Token/cost sensitive session | **§1** (all), **§7.1** | — |
| Ambiguous brief | **§6.1** first, then route | — |
| Setting up the repo | **§8**, **§9** | — |

**Load order (cache-stable):**
`§0` → `§1.1` → `§1.2` → `§1.3` → `§2` → `§3` → `§4` → `§5` → `§6` → `§7` → `§8` → `§9`

**Three hard rules before anything else:**
1. **Never reorder the prefix.** (§1.2)
2. **Design Read before UI code.** (§4.1)
3. **Intent Checkpoint before non-trivial work.** (§6.1)

---

## §0 — What V4 Changes (One Screen)

| Area | V3 | V4 |
| :--- | :--- | :--- |
| Token cost | Implied efficient, unmeasured | Measured + cache contract + model profiles |
| Frontend | Banlist + audit | Design Read, three-tier rules, craft checks, `DESIGN.md` |
| Task model | Linear phases | Subgoal graph + mid-flight verification |
| Verification | Gate at delivery | Behavioral split: completion + compliance |
| Intent | Implicit "scope" | Explicit checkpoint + one clarifying question |
| Modularity | Coupled | Split: `anti-slop-audit` (cheap) vs `engineering-workflow` (full) |

**Nothing removes a V3 file.** All additions are opt-in layers.

---

## §1 — Token Efficiency & Model Adaptation

### §1.1 `BENCHMARKS.md` (new, repo root)

**Purpose:** Replace architectural claims with measured numbers.

**Table A — Static token cost** (report tiktoken cl100k + one second tokenizer):

| Artifact | Tokens |
| :--- | :--- |
| `SKILL.md` standalone | measure |
| `START_HERE.md` + all `01-Core/*` | measure |
| One phase card | measure |
| Full workflow entry | measure |
| One verification gate | measure |
| `05-Design-System` full load | measure |

**Table B — Session cost** on a fixed reference task ("add form validation to an existing React form"):
- total tokens · **fresh input tokens** · **cache-read tokens** · **cache-hit rate**
- Report *fresh share*, not just totals. Fresh input costs ~50× cache reads. Total tokens hide the real cost.

**Table C — Break-even** for task sizes S / M / L:
- `(tokens with framework) − (tokens without)`
- whether fewer correction cycles offset the overhead

**Table D — Failure modes:** tasks where the full workflow **did not** catch a defect. Publish misses, not just wins.

### §1.2 `01-Core/Cache-Contract.md` (new)

**Why:** Switching system prompts mid-session changes the prefix and **silently breaks prompt-cache reuse** — no error, correct answer, full price. One character in the wrong place invalidates a 40k-token discount.

**Rules:**
1. **Order is frozen.** `01-Core` loads first, in fixed documented order. Never reorder, never interleave.
2. **Phase cards and standards load after the stable prefix** — via on-demand tool results, not system-prompt rewrites.
3. **`reopen` is a cache-rewrite event.** Verifier records `cache_invalidated: true` + reason.
4. **`--stable-prefix` mode** in CLI: asserts byte-identical leading tokens across turns; any change is a hard error.
5. **Never inject timestamps, session IDs, or volatile data into the prefix.** They belong in the recovery record or tool results.

### §1.3 `01-Core/Model-Profiles.md` (new)

**Why:** One prompt contract no longer fits all models. Newer models do better with *less* instruction: OpenAI reports **shorter system prompts scored 10–15% higher while cutting tokens 41–66% and costs 33–67%**. Older/smaller models need *more*.

**Host declares profile. Verifier checks loaded artifacts match.**

#### Profile: `frontier`
*Applies to: GPT-5.6-class, latest Claude, latest Gemini*

| Setting | Value |
| :--- | :--- |
| Instruction density | Outcome-first, minimal rules |
| What loads | Core rules only; phase cards as 1-line summaries |
| Standards | Load only when explicitly triggered |
| Phase cards | Summarized, not full |
| Examples | None unless asked |
| Token target | ≤ 1.5k system prefix |
| Failure mode to watch | Strict contract-following makes conflicting rules *more* harmful — run conflict linter |

#### Profile: `standard`
*Applies to: mid-tier models, previous-gen frontier*

| Setting | Value |
| :--- | :--- |
| Instruction density | Structured, concise |
| What loads | Core + workflow + triggered standards |
| Token target | 800–2,000 token system budget |
| Examples | One per standard, inline |
| Failure mode to watch | Drift over long sessions — re-inject core rules every ~8 turns |

#### Profile: `explicit`
*Applies to: smaller open models, legacy models, local models*

| Setting | Value |
| :--- | :--- |
| Instruction density | Full rules + worked examples |
| What loads | Current V3 defaults + `03-Standards` examples |
| Examples | Required for every rule category |
| Failure mode to watch | Hollow Completion (§5.3) — run behavioral checks religiously |

#### Profile selection rules
- If the host does not declare a profile → default to **`standard`**.
- If a task fails verification twice → **escalate** one profile step (`frontier → standard → explicit`).
- If token budget is exceeded → **downgrade** one step only if the model is `frontier` or `standard`.
- Record the active profile in the recovery record (`"profile": "standard"`).

### §1.4 Conflict linter (extend `06-Verification/Checks/verify.py`)

**Why:** Strict contract-following makes contradictory rules a latency and reliability bug.

**Command:** `verify.py lint-conflicts`
- extract all `MUST / MUST NOT / ALWAYS / NEVER` with file + line
- flag contradictory pairs (same subject, opposite polarity)
- flag duplicate definitions (e.g., two meanings of "verified delivery")
- exit non-zero on unresolved conflicts

### §1.5 Recovery record schema + cap

**Hard cap: ≤ 400 tokens.**

```json
{
  "version": "4.0",
  "profile": "frontier|standard|explicit",
  "task": "<one-line outcome restatement>",
  "intent_confidence": "high|medium|low",
  "clarifications": [{"q": "...", "a": "...", "at": "scope"}],
  "subgoals": [{"id": "g1", "status": "done|blocked|invalidated", "evidence": "sha256:..."}],
  "design_read": "<one sentence or null>",
  "open_questions": ["..."],
  "cache_prefix_hash": "sha256:..."
}
```

**Rules:**
- Recovery **re-injects state** without invalidating the stable prefix.
- Recovery ≠ re-deriving state from source. The agent **must label which it did**.
- `cache_prefix_hash` lets the verifier detect accidental prefix change.

### §1.6 Split the audit from the workflow

| Entry point | Job | Cost | When |
| :--- | :--- | :--- | :--- |
| `anti-slop-audit` | Style/UI/copy pass | Cheap | Every deliverable |
| `engineering-workflow` | Full scope → intent → subgoal → verify → handover | Full | Consequential work |

New files: `02-Workflow/anti-slop-audit.md`, `02-Workflow/engineering-workflow.md`.

---

## §2 — Core Operating Rules (Always Active)

### §2.1 Applicability
Routine local changes → skill card + targeted check.
Larger, uncertain, or consequential work → full workflow.

### §2.2 Instruction priority
When rules conflict, resolve in this order: **§2.3 Hard Gate → §2.1 Applicability → §3 Task Model → §4 Frontend → §5 Verification → §6 Intent**.

### §2.3 Hard Gate (non-negotiable, never exempt)
- **Honesty** — no fake stats, no fabricated testimonials, no dead links
- **Function** — every control works or is visibly disabled
- **Accessibility** — focus states, contrast, semantic HTML, reduced-motion
- **No non-functional decorative elements**

### §2.4 Evidence over claims
The verifier **grades evidence, not self-reports.** "I followed the rule" is not evidence. A file hash, test output, or inspected artifact is.

### §2.5 Cache stability
Follow §1.2. Never reorder prefix. Never inject volatile data into prefix.

### §2.6 Anti-slop audit (lightweight entry)
For quick passes only:
1. Run Design Read (§4.1) if UI is involved.
2. Check Typography, Color, Layout, Motion, Resilience (§4.3).
3. Scan for AI tells: generic gradients without purpose, three near-identical blues, identical card padding, all-caps eyebrow over every section, mono font on buttons, pulsing dots with no state.
4. Report findings. Do not run full workflow.

---

## §3 — Task Execution Model

### §3.1 Subgoal graph (replaces linear phase cards)

Linear pipelines degrade on intricate work — they lack strategic decomposition, state persistence, and autonomous error correction.

**Rules:**
1. Each phase produces a **verifiable exit condition**.
2. The agent emits a **subgoal graph** — executable, verifiable subgoals with dependencies.
3. A **tracker** records `done / blocked / invalidated` + evidence hash per subgoal.
4. **Reopening a phase updates the graph** — never restarts the pipeline.
5. `invalidated` subgoals must be **re-planned**, not silently skipped.

**Graph node schema:**
```json
{"id":"g1","depends_on":[],"exit_condition":"...","status":"pending|done|blocked|invalidated","evidence":"sha256:..."}
```

### §3.2 Mid-flight verification

The sharpest improvement from verifier-correction loops occurs in the **first loop**; iterating removes structural errors a single pass misses.

**Rules:**
- Run a **targeted check after each subgoal**.
- Run a **full gate at delivery**.
- Use the `phase-barrier` pattern: stage state machine with **evidence hashes and recent test results** in a workspace state file. The agent **cannot skip steps or fake output**.

### §3.3 Behavioral verification split

Research on constraint-following identifies two distinct failure syndromes:

| Syndrome | Definition |
| :--- | :--- |
| **Hollow Completion** | "This is complete" when it demonstrably is not |
| **Surface Compliance** | "I understand the constraint" then output violates it |

Core finding: **instruction understanding and instruction following are partially separate neural processes**, and models are trained more strongly to *acknowledge* intent than to *satisfy* it.

**Split into two checks:**

| Check | Question | Method |
| :--- | :--- | :--- |
| **Completion check** | Does the artifact exist and satisfy the spec? | inspect files/tests/output |
| **Compliance check** | Does the artifact violate any stated constraint? | scan artifact against constraint list |

Both **grade evidence, not self-reports.**

---

## §4 — Frontend Craft System

### §4.1 Design Read gate (new: `02-Workflow/Design-Read.md`)

**Trigger:** any task that produces or modifies UI.

**Rule:** Before writing UI code, emit a **Design Read** — one sentence naming **audience, personality, and visual direction**:

> *"Reading this as a B2B analytics dashboard for ops leads, in a calm utilitarian style with high data density, dial ENERGY 2 / RHYTHM 3 / MOTION 1."*

**Decision tree:**
```
Can you produce the sentence from brief + repo?
├─ YES → record it, proceed
├─ AMBIGUOUS → ask EXACTLY ONE question, then proceed
├─ NO DIRECTION → label output DRAFT, set dials low, say so
└─ CANNOT PRODUCE → do not write UI code
```

**Why:** Slop and good design use the **same techniques** — gradients, glass, badges, motion — and differ only in *purpose*. A filter subtracts; liveliness has to be added. A sterile result means direction was missing, not that the filter failed.

### §4.2 Three-tier frontend rules (rewrite `05-Design-System`)

**Tier 1 — Hard Gate** (never exempt): honesty, function, accessibility, no non-functional decoration. See §2.3.

**Tier 2 — Purpose-Gate** (allowed only with a stated reason): gradients, glassmorphism, badges, motion, shadows, accent colors.
- **Rule:** technique without stated purpose is banned; technique with stated purpose is craft.
- Reason is recorded in the Design Read or a code comment.

**Tier 3 — Liveliness Toolkit** (positive dials, not bans):

| Dial | 1 | 2 | 3 |
| :--- | :--- | :--- | :--- |
| **ENERGY** | quiet, monochrome | balanced | bold, high-contrast |
| **RHYTHM** | uniform density | varied spacing | strong asymmetry |
| **MOTION** | none | subtle transitions | deliberate choreography |

**Positive levers:** one focal point per screen · hierarchy by size/weight/position · whitespace as structure · one deliberate accent · one identity motif.

### §4.3 Craft verification checklist

- **Typography:** not Inter/Roboto/Arial/system-ui as the *only* face; one display + one body face chosen on purpose; ≤1 emphasized headline word per page; no all-caps eyebrow over every section; mono only for code/copyable strings.
- **Color:** one brand primary token; no three near-identical blues; colors named by **meaning** (`--color-action`, `--color-warning`); body text ≥ 4.5:1.
- **Layout & shape:** hierarchy from size/weight/position — not every card with identical padding, height, radius, shadow; radius family of 2–3 steps tied to size; no badges/pulsing dots without real state.
- **Motion:** ease-out-expo/quart; 100–800ms; `transform`/`opacity` only; respect `prefers-reduced-motion`; no bounce/elastic.
- **Resilience:** container queries; logical properties; `min-width: 0` on flex/grid items; fluid type via `clamp()`; no hard-coded px font sizes.

### §4.4 Design-token gate + `DESIGN.md`

**Why:** Feeding a design system to the agent **cut token costs 22.5%** at Coinbase; token adoption jumped **56% → 84%** of teams in a year.

**Require:** Reference → Semantic → Component token layers. Ban token sprawl.

**Add `DESIGN.md`** (loaded on demand):
- brand direction + personality
- palette (semantic tokens, not raw hex)
- type scale + chosen faces
- spacing/radius scale
- motion rules + durations
- one identity motif
- Design Read vocabulary (allowed styles, banned styles)

---

## §5 — Verification Schema & CLI

### §5.1 State file (per task)

```json
{
  "schema": "4.0",
  "profile": "frontier|standard|explicit",
  "intent": {"restatement":"...","confidence":"high|medium|low","clarifications":[]},
  "design_read": {"sentence":"...","dials":{"energy":2,"rhythm":3,"motion":1},"draft":false},
  "subgoals": [{"id":"g1","exit_condition":"...","status":"done","evidence":"sha256:...","checked_at":"midflight|delivery"}],
  "checks": {
    "completion": {"status":"pass|fail","evidence":[]},
    "compliance": {"status":"pass|fail","violations":[]},
    "craft": {"status":"pass|warn|fail","findings":[]},
    "alignment": {"status":"aligned|partial|misaligned","notes":"..."}
  },
  "cache": {"prefix_hash":"sha256:...","invalidated":false,"reason":null},
  "verifier_certifies": ["evidence_recorded","schema_valid"],
  "verifier_does_not_certify": ["comprehension","release_readiness","intent_correctness"]
}
```

### §5.2 CLI commands

| Command | Purpose |
| :--- | :--- |
| `verify.py integrity` | (existing) manifest hashes |
| `verify.py lint-conflicts` | contradictory rules across folders |
| `verify.py benchmark` | emit token cost report → `BENCHMARKS.md` |
| `verify.py stable-prefix` | assert byte-identical leading prefix |
| `verify.py grade <state.json>` | evaluate completion/compliance/craft/alignment |

### §5.3 What the verifier does NOT certify

- Comprehension
- Release readiness
- Intent correctness

State this in every report. The verifier records and validates evidence; it does not certify understanding.

---

## §6 — Intent Alignment

### §6.1 Pre-execution intent checkpoint (new: `02-Workflow/Intent-Checkpoint.md`)

**Trigger:** non-trivial task, before execution.

**Why:** Ambiguous briefs are the **default**, not the exception. High autonomy on ambiguous queries "often leads to prolonged execution with unsatisfactory outcomes." The bottleneck is the **intention expression gap** — humans struggle to convey high-dimensional intent; the agent should **actively probe** to resolve its own uncertainty.

**Protocol:**
1. **Restate** the request in one sentence, naming the **outcome** the user wants — not the **action** they asked for.
2. **Name the top two interpretations** if more than one is plausible.
3. **Ask exactly one question** if the interpretations lead to materially different work — not a list, and not a question answerable by reading the repo.
4. **Record the answer** in the recovery record so later phases don't re-litigate it.

**Constraint:** the clarification step receives the **full trajectory / recovery record**, so it never asks for information already established.

**Decision tree:**
```
Can you restate the OUTCOME in one sentence?
├─ YES → is there >1 plausible interpretation?
│         ├─ YES → ask ONE question if they diverge materially
│         └─ NO  → proceed
└─ NO  → ask ONE question before proceeding
```

### §6.2 Alignment rubric

At delivery, score:

| Question | Score |
| :--- | :--- |
| Does it solve the **named problem** for the **named user**? | ✓/✗ |
| Does it violate any **explicit constraint**? | ✓/✗ |
| Does it match the **Design Read** direction (if UI)? | ✓/✗ |
| Are **open questions** surfaced rather than silently resolved? | ✓/✗ |

Overall: `aligned / partially / misaligned` + evidence.

---

## §7 — Folder Structure

```
01-Core/
  Mandatory-Rules.md
  Instruction-Priority.md
  Execution-Modes.md
  Decision-Authority.md
  Applicability.md
  Compliance.md
  Cache-Contract.md          NEW  (§1.2)
  Model-Profiles.md          NEW  (§1.3)
02-Workflow/
  START_HERE.md
  Phase cards …              REVISED (exit conditions + subgoal hooks)
  Design-Read.md             NEW  (§4.1)
  Intent-Checkpoint.md       NEW  (§6.1)
  Subgoal-Graph.md           NEW  (§3.1)
  anti-slop-audit.md         NEW  (§2.6)
  engineering-workflow.md    NEW  (§1.6)
03-Standards/
  …                          REVISED (link to craft checklists)
04-Resource-Bank/
05-Design-System/
  rules.md                   REVISED (three-tier, §4.2)
  craft-checklist.md         NEW  (§4.3)
  DESIGN.md.template         NEW  (§4.4)
  Liveliness-Toolkit.md      NEW  (§4.2 Tier 3)
06-Verification/
  Checks/verify.py           REVISED (+4 commands, §5.2)
  schemas/state.v4.json      NEW  (§5.1)
  Behavioral-Checks.md       NEW  (§3.3)
07-Learning/
08-Frontend-Library/
09-Resource-Router/
10-Installation/
11-CLI/
BENCHMARKS.md                NEW (repo root, §1.1)
```

---

## §8 — New File Contents (Drop-In Ready)

### `02-Workflow/Design-Read.md`
```md
# Design Read (UI tasks)
TRIGGER: task creates or modifies UI.
OUTPUT (before code):
  "Reading this as <audience> for <goal>, in <style> style,
   dial ENERGY <1-3> / RHYTHM <1-3> / MOTION <1-3>."
IF ambiguous -> ask EXACTLY ONE question.
IF no direction -> label DRAFT, dials low.
IF cannot produce the sentence -> do not write UI code.
RECORD the sentence in the recovery record.
```

### `02-Workflow/Intent-Checkpoint.md`
```md
# Intent Checkpoint
TRIGGER: non-trivial task, before execution.
1. Restate OUTCOME in one sentence (not the action).
2. List top two interpretations if plausible.
3. Ask EXACTLY ONE question if interpretations diverge materially.
4. Record answer in recovery record.
RULE: never ask what the repo already answers.
```

### `01-Core/Model-Profiles.md`
```md
# Model Profiles
Host declares profile; verifier checks loaded artifacts match.

frontier  -> outcome-first, minimal rules, <=1.5k prefix
standard  -> structured, concise, 800-2000 token budget
explicit  -> full rules + worked examples

Default if undeclared: standard
Escalate one step after two verification failures.
Downgrade one step if token budget exceeded (frontier/standard only).
Record active profile in recovery record.
```

### `01-Core/Cache-Contract.md`
```md
# Cache Contract
- Core rules load FIRST, fixed order, never reorder.
- Phase/standards load AFTER prefix, via tool results.
- reopen = cache_invalidated true + reason.
- --stable-prefix asserts byte-identical leading tokens.
- Never inject timestamps/session IDs/volatile data into prefix.
```

### `BENCHMARKS.md` (skeleton)
```md
# V4 Benchmarks
## Static token cost
| Artifact | cl100k | tokenizer2 |
## Session cost (reference task)
total | fresh | cache-read | cache-hit rate
## Break-even (S/M/L)
## Failure modes (where workflow missed a defect)
```

---

## §9 — Migration & Roadmap

### §9.1 Migration from V3 (non-breaking)

1. Existing V3 installs continue to work; V4 layers are optional.
2. **Add `BENCHMARKS.md` first** — evidence base for every later claim.
3. **Add Cache-Contract + Model-Profiles** to `01-Core` (small, high leverage).
4. **Rewrite `05-Design-System`** to three tiers; keep V3 bans as Tier-1/2 examples.
5. **Split workflow entry points** (§1.6).
6. **Add Design Read + Intent Checkpoint** as gates (one sentence / one question → near-zero token cost).
7. **Extend `verify.py`** with four commands (§5.2); keep old behavior default.
8. **Tag `V4.0.0`** with migration note in README.

### §9.2 Success metrics

| Metric | Target |
| :--- | :--- |
| Static token cost of `SKILL.md` | measured, ≤ 1.5k |
| Cache-hit rate on multi-turn session | measured, report fresh share |
| Routine-task overhead vs. no framework | ≤ 15%, or documented break-even |
| Correction cycles before acceptance | decrease vs. V3 |
| Behavioral compliance check pass rate | measured, including known misses |
| Design Read produced on UI tasks | 100% of UI tasks |

### §9.3 Roadmap

| Version | Scope |
| :--- | :--- |
| **V4.0** | Benchmarks, cache contract, model profiles, conflict linter, recovery schema |
| **V4.1** | Design Read, three-tier frontend rules, craft checklist, `DESIGN.md` |
| **V4.2** | Subgoal graph, mid-flight verification, behavioral checks |
| **V4.3** | Intent checkpoint, alignment rubric, workflow split |

---

## QUICK REFERENCE CARD — Print This

**Before any task:**
- [ ] Declared model profile? (§1.3)
- [ ] Intent Checkpoint done? (§6.1) — one-sentence outcome restatement
- [ ] One clarifying question asked if needed? (§6.1)

**Before UI code:**
- [ ] Design Read emitted? (§4.1)
- [ ] Hard Gate satisfied? (§2.3)
- [ ] Purpose-Gate reasons recorded for Tier-2 techniques? (§4.2)

**During work:**
- [ ] Subgoal graph created? (§3.1)
- [ ] Mid-flight check after each subgoal? (§3.2)
- [ ] Prefix untouched? (§1.2)

**At delivery:**
- [ ] Completion check (evidence, not claims)? (§3.3)
- [ ] Compliance check (artifact vs constraints)? (§3.3)
- [ ] Craft check (if UI)? (§4.3)
- [ ] Alignment rubric scored? (§6.2)
- [ ] Open questions surfaced? (§6.2)
- [ ] Verifier non-certifications stated? (§5.3)

---

## BOTTOM LINE

V3 proves the work was done **carefully**. V4 proves the work was the **right work** — and that the frontend feels **chosen, not averaged**.

Every addition fits progressive disclosure: Design Read is one sentence, Intent Checkpoint is one question, behavioral checks are rubric items, benchmarks are a build step.

**Highest-leverage change: `BENCHMARKS.md` + Cache Contract.** Once the token curve is visible, every other tuning decision becomes evidence-based instead of architectural faith.

**Model adaptation in one line:** `frontier` → less instruction, outcome-first; `standard` → balanced; `explicit` → full rules + examples. Default `standard`; escalate after two failures; downgrade if over budget.

---

**End of V4 specification.** Copy the whole document into the repo as `V4-SPEC.md`, then implement §9.1 in order.