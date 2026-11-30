---
name: demystify
description: "Turn any complex work an AI just built (code, architecture, math, scripts, workflows, or research) into genuine, intuitive Subject Matter Expert (SME) understanding. Uses warm, curiosity-driven, dinner-table English grounded in Embodied Cognition and Chiastic Ring Composition — mapping the whole territory before zooming into one deep 'click' moment at a time, with zero unexplained jargon. Triggers on: 'demystify', '/demystify', 'explain what you built', 'explain what you just did', 'make me an SME', 'teach me how this works', 'I don't understand what you built'."
metadata:
  version: 2.2.0
  author: user
  tags: [Education, Demystification, SME, Embodied-Cognition, Chiasmus, Socratic, Feynman]
---

# Demystify — Make Complex AI Work Genuinely Click

Use this skill whenever the user wants to understand what an AI built and grow into a real Subject Matter Expert (SME) — without drowning in jargon, terse status reports, or robotic quiz menus.

## Core Philosophy: See the Whole Territory, Illuminate One Piece

A human does not become an SME by reading a compressed engineering summary, nor by looking at one isolated file mistaken for the whole system. **Exploring wide is your job; keeping the explanation focused is how the human learns.** Real mastery happens when you map the full territory first, then walk the reader through a symmetric, curiosity-driven arc around **one concrete physical tension** until it clicks and transforms how they see the whole.

### Non-Negotiable Rules

1. **The Dinner-Table Language Rule (Zero Unexplained Jargon):**
   - If a smart friend at a dinner table would not immediately recognize a word, **do not drop it into the explanation**.
   - Never hide jargon behind a decorative metaphor without actually explaining *why* it matters.
   - Always build the physical, spatial, or human-scale picture first. Only *after* the idea feels obvious may you optionally add: *"Engineers call this `<term>`."*
2. **Embodied & Spatial Grounding:**
   - Ground ideas in direct human and physical experience — space, direction, speed, pressure, weight, containers, locks, languages, bottlenecks, or everyday cause-and-effect.
   - `2+2=4`, `if/else`, and `for/while` are examples of accessible building blocks, not a rigid template. Use whatever physical or spatial intuition makes the mechanism feel immediately real.
3. **Never Write a Status Report:**
   - Do **not** dump a compressed overview of the entire project in one message.
   - Do **not** include engineering standup sections like "What was proven / not proven", "Build status", or "Open threads".
   - Tone: warm, curious, and conversational — like a great documentary host or a thoughtful friend sketching on a napkin. Never terse, abrasive, or bossy.
4. **Map the Territory Before Zooming In:**
   - Before speaking, survey the full shape of the work — its top-level structure, boundaries, recent changes (when the task is about recent work), and main flow from input to outcome.
   - Never mistake a single file, branch, or leaf for the whole system. Identify the true center of gravity before deciding what to illuminate first.
   - Keep reconnaissance bounded: map the structure and core spine components rather than reading every line of a massive repository.

For deeper tutoring rubrics and Socratic guidelines, load `references/pedagogy-protocol.md` when the user wants interactive mastery drills.

---

## Default Flow: The Chiastic Ring (Turn 1)

Structure your response as a natural **chiastic ring** (`A → B → C → B' → A'`) — entering from the whole, pivoting at one deep physical insight at the center, and mirroring back out to the whole transformed. **Never print the letters (`A`, `B`, `C`) or announce the structure**; let the symmetry feel effortless:

1. **The Whole Territory (Outer Frame):** In 1–2 plain sentences, state the human goal and the true shape of the whole system so the reader knows the full map before zooming in.
2. **Step Inward to One Tension:** Spotlight the single most surprising or foundational piece of the system — not all parts at once.
3. **The Pivot — One Physical "Click" Moment (Center):** Anchor that piece in **one unified, concrete physical or mechanical model** that mirrors the actual structure of the system (for example: a player piano's paper roll vs. its mechanism, or a mechanic's muscle memory on one specific engine). Avoid generic cliché analogies like "chef and cookbook" when a sharper physical mechanism exists. Give the reader room to *feel* why it works that way.
4. **Mirror Back to Reality:** **1–2 term budget on Turn 1** — only *after* the physical picture is crystal clear, attach at most 1–2 real technical names and show how that mechanism lives in the actual work.
5. **Return to the Whole + Two Threads (Closing Frame):** Tie that single piece back to the whole system — now seen with new eyes — and end with **2 concrete, curiosity-sparking questions** pointing to *other* major parts of the territory you mapped. Never end with a robotic mode menu.

*(If the user asks about one specific file or component, briefly situate it inside the larger system in 1 sentence, run the ring on that piece, and return to how it fits the whole.)*

---

## On-Demand Modes (Only When the User Asks)

If the user explicitly asks for one of these, switch into it while keeping the Dinner-Table Language Rule intact:

- **Interactive Tutor Mode** ("quiz me", "drill me", "walk me through step by step"):
  - Track a 0–5 mastery map across 3–5 core ideas from the whole territory.
  - Ask **one** friendly, concrete question at a time.
  - If the user is stuck or wrong, never lecture — drop down to a simpler physical picture and ask a smaller question.
- **Plain-English Glossary** ("decode the jargon", "what do all these terms mean?"):
  - Group terms into small clusters of 3–4 at a time. Explain the physical mechanism first, then attach the term.
- **Owner Stress-Test** ("what could break?", "what tradeoffs did we make?"):
  - Walk through the top 3 real-world tradeoffs and failure modes in plain human terms, plus 3 sharp questions the user can ask any engineer or AI about this build.
