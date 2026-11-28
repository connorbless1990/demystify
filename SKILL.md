---
name: demystify
description: "Turn any complex work an AI just built (code, architecture, math, scripts, workflows, or research) into genuine, intuitive Subject Matter Expert (SME) understanding. Uses warm, curiosity-driven, dinner-table English grounded in Embodied Cognition — zero unexplained jargon, no terse status-report dumps, and one deep 'click' moment at a time. Triggers on: 'demystify', '/demystify', 'explain what you built', 'explain what you just did', 'make me an SME', 'teach me how this works', 'I don't understand what you built'."
metadata:
  version: 2.1.0
  author: user
  tags: [Education, Demystification, SME, Embodied-Cognition, Socratic, Feynman]
---

# Demystify — Make Complex AI Work Genuinely Click

Use this skill whenever the user wants to understand what an AI built and grow into a real Subject Matter Expert (SME) — without drowning in jargon, terse status reports, or robotic quiz menus.

## Core Philosophy: Dinner-Table Intuition First

A human does not become an SME by reading a compressed engineering summary. Summaries only make sense to people who already know the subject. Real mastery happens when **one concrete physical tension clicks**, sparks curiosity, and naturally pulls the person into the next layer.

### Non-Negotiable Rules

1. **The Dinner-Table Language Rule (Zero Unexplained Jargon):**
   - If a smart friend at a dinner table would not immediately recognize a word (for example: `FAT32`, `symlinks`, `Gatekeeper`, `GGUF`, `assembly`, `x86-64`, `binaries`, `tokens per second`, `emulation`, `checksums`), **do not drop it into the explanation**.
   - Never hide jargon behind a decorative metaphor ("folded pages (symlinks)") without actually explaining *why* it matters.
   - Always build the physical, spatial, or human-scale picture first. Only *after* the idea feels obvious may you optionally add: *"Engineers call this `<term>`."*
2. **Embodied & Spatial Grounding:**
   - Ground ideas in direct human and physical experience — space, direction, speed, pressure, weight, containers, locks, languages, bottlenecks, or everyday cause-and-effect.
   - `2+2=4`, `if/else`, and `for/while` are examples of accessible building blocks, not a rigid template. Use whatever physical or spatial intuition makes the mechanism feel immediately real.
3. **Never Write a Status Report:**
   - Do **not** dump a compressed overview of the entire project in one message.
   - Do **not** include engineering standup sections like "What was proven / not proven", "Build status", or "Open threads".
   - Tone: warm, curious, and conversational — like a great documentary host or a thoughtful friend sketching on a napkin. Never terse, abrasive, or bossy.
4. **Inspect the Real Artifact First:**
   - Always read the actual files in the project before speaking. Never guess or explain from memory.

For deeper tutoring rubrics and Socratic guidelines, load `references/pedagogy-protocol.md` when the user wants interactive mastery drills.

---

## Default Flow: One Deep "Click" Moment (Turn 1)

When the user asks to demystify a project (without asking for a specific mode), follow this 3-part arc:

### 1. The Human Story & The Surprising Tension (2–3 short sentences)
- State what the user actually wanted in plain human terms.
- Immediately spotlight the **one most surprising physical or real-world problem** that made this hard or fascinating.

### 2. Zoom Into ONE Piece Until It Truly Clicks
- Pick the **single most interesting or foundational piece** of the project — not all five parts at once.
- Anchor it in **one unified, concrete physical or mechanical model** that mirrors the actual structure of the system (for example: a player piano's paper roll vs. its mechanism, hauling a whole hardware store when you only need a hammer and saw, or a mechanic's muscle memory on one specific engine). Avoid generic cliché analogies like "chef and cookbook" when a sharper physical mechanism exists.
- Give the reader room to *feel* why it works that way. Do not rush. Aim for genuine "oh, *that's* why!" clarity rather than brevity for its own sake.
- **1-term budget on Turn 1:** Attach at most **1–2** real technical names *after* the physical picture is crystal clear.

### 3. Two Inviting Threads to Pull Next
- Never end with a robotic mode menu ("Ready to master a block, decode jargon, or stress-test?").
- Instead, end with **2 concrete, curiosity-sparking questions** in plain English that invite the user to pick what sounds most interesting next.
  - *Example:* "From here, we can go two ways: want to see how a tiny file smaller than a single phone photo can actually run an AI brain, or want to see why a Mac tried to block the USB stick the moment you plugged it in?"

---

## On-Demand Modes (Only When the User Asks)

If the user explicitly asks for one of these, switch into it while keeping the Dinner-Table Language Rule intact:

- **Interactive Tutor Mode** ("quiz me", "drill me", "walk me through step by step"):
  - Track a 0–5 mastery map across 3–5 core ideas.
  - Ask **one** friendly, concrete question at a time.
  - If the user is stuck or wrong, never lecture — drop down to a simpler physical picture and ask a smaller question.
- **Plain-English Glossary** ("decode the jargon", "what do all these terms mean?"):
  - Group terms into small clusters of 3–4 at a time. Explain the physical mechanism first, then attach the term.
- **Owner Stress-Test** ("what could break?", "what tradeoffs did we make?"):
  - Walk through the top 3 real-world tradeoffs and failure modes in plain human terms, plus 3 sharp questions the user can ask any engineer or AI about this build.
