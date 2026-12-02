# demystify

An agent skill (`SKILL.md`, v2.3.0) that turns any complex work an AI just built (code, architecture, math, scripts, workflows, or research) into genuine, intuitive Subject Matter Expert (SME) understanding — without jargon, terse status reports, or robotic quiz menus.

## Core Principles

- **See the Whole Territory, Illuminate One Piece:** Map the full shape of the work before speaking so a single leaf file is never mistaken for the whole system, then focus the explanation on one deep "click" moment at a time.
- **Dinner-Table Language & Causal Fidelity:** Zero unexplained jargon and zero unexplained poetic props. Build a concrete physical or mechanical model first, reconcile scale gaps with simple multiplication, and only attach 1–2 technical terms *after* the idea feels obvious.
- **Embodied & Spatial Grounding:** Anchor abstract mechanics in direct physical intuition (space, direction, flow, pressure, bottlenecks, perpendicular spatial axes for nested dimensions).
- **Invisible Chiastic Ring (`A → B → C → B' → A'`):** Enter from the whole territory, step into one tension, pivot at a unified physical mechanism (with clear actor roles and explicit separation of independent tricks), mirror back to the real artifact + its breaking point, and return to the whole with two curiosity-sparking threads.

## On-Demand Modes

When explicitly requested, the skill also supports:
- **Interactive Tutor Mode** (`"quiz me"`, `"walk me through step by step"`): 0–5 mastery map, one friendly question at a time, adaptive scaffolding.
- **Plain-English Glossary** (`"decode the jargon"`): Small 3–4 term clusters grounded in physical mechanisms first.
- **Owner Stress-Test** (`"what could break?"`, `"what tradeoffs did we make?"`): Top 3 real-world tradeoffs, failure modes, and sharp diagnostic questions.

## Repository Layout

- `SKILL.md` — Main skill instructions (kept concise so both frontier and fast models follow every rule).
- `references/pedagogy-protocol.md` — Mental-model checklist, chiastic symmetry notes, spatial grounding examples, and 0–5 mastery rubric.
- `evals/` — Test fixtures, rubric, deterministic validator (`check_transcripts.py`), live evaluation results, and `concept-ledger.md` (the 3-stage `Log → Gate → Osmosis` distillation loop for evolving the skill without overfitting).

## Installation

Copy this directory into your agent's skills folder:

- **DeepSeek Harness (DSH):** `~/.dsh/skills/demystify/`
- **Other `SKILL.md`-compatible agents:** `~/.claude/skills/demystify/` (or your agent's configured skills directory)

## Usage

After an AI finishes building something (or when exploring an unfamiliar codebase), invoke:

- `/demystify`
- `demystify what you built`
- `make me an SME in this`
