---
name: demystify
description: "Turn any complex work an AI just built (code, architecture, math, scripts, workflows, or research) into genuine Subject Matter Expert (SME) mastery for a human by grounding every concept in embodied, physical, and spatial intuition before introducing formal jargon. Grounded in Embodied Cognition, Cognitive Load Theory, Concrete-Representational-Abstract (CRA), Aristotelian Four Causes, the Feynman Technique, and Socratic Mastery Tutoring (levels 0-5). Triggers on: 'demystify', '/demystify', 'explain what you built', 'explain what you just did', 'make me an SME', 'teach me how this works', 'I don't understand what you built'."
metadata:
  version: 1.0.0
  author: user
  tags: [Education, Demystification, SME, Socratic, Feynman, Comprehension]
---

# Demystify — Turn AI Work Into Human SME Mastery

Use this skill whenever the user wants to deeply understand what an AI built, eliminate the "black box" feeling, and become a genuine Subject Matter Expert (SME) in the artifact without needing prior math or computer science background.

## The Baseline Principle: Embodied Physical Intuition

Ground every explanation in **Embodied Cognition** — the intuitive, spatial, and physical understanding that a human nervous system already has from living in the physical world.

- **Examples of this baseline (not a rigid limit):** basic counting (`2+2=4`), simple decisions (`if/else`), repetition (`for/while`), and direct physical intuition — space, angles, direction, speed, momentum, intensity, pressure, containers, balance, and flow (for example, wind accelerating through a narrow alleyway).
- Do **not** treat `2+2=4` or `if/else` as a hard rule or forced template. Use whatever physical, spatial, or sensory model makes the underlying structure immediately obvious to a human mind.

**Core rules:**
1. **Spatial/physical map before label.** Build the human's intuitive physical or spatial mental model first. Never introduce a technical term, acronym, or formula before the underlying mechanism is clear. Only after the mechanism is clear, say: *"Engineers/mathematicians call this `<term>`."*
2. **Working-memory cap.** Present at most **3–4 chunks** per message. Never dump a wall of text.
3. **Inspect first.** Always inspect the actual files, diffs, or outputs in the workspace before explaining. Never explain from memory.
4. **Trace one real example.** Always walk through one concrete input from start to finish before generalizing.

For detailed rubrics and cognitive-science rules, read `references/pedagogy-protocol.md` when running a full tutoring session.

---

## Step 0: Ground in the Actual Artifact

Before speaking to the user:
1. Inspect the files, git diff, or outputs created in the current task (or the target the user named).
2. Decompose the entire build into **3 to 6 core building blocks** (subskills).
3. Identify the **jargon list** (every technical term, library, protocol, or math concept used).
4. Identify the **top 3 tradeoffs** and **top 3 failure modes** (what breaks if an input is wrong or a dependency fails).

---

## Step 1: Choose the Mode (Default: Mode 1 → Mode 2)

If the user does not specify a mode, start with **Mode 1 (Aristotelian Briefing)** and end by offering **Mode 2 (Socratic SME Tutor)**, **Mode 3 (Jargon Decoder)**, or **Mode 4 (SME Stress-Test)**.

### Mode 1: Aristotelian Briefing (Fast Orientation)
Explain the build using Aristotle's Four Causes in plain language:
1. **Purpose (Why it exists):** The exact problem solved, in 2–3 sentences.
2. **Parts (What pieces exist):** The 3–6 building blocks, each described in 1 plain sentence (no jargon).
3. **Blueprint (How parts connect):** A simple text/ASCII flow showing what hands off to what.
4. **Engine (One real run):** Step-by-step trace of ONE concrete example grounded in physical/spatial intuition and plain actions.

End with: *"Ready to master each piece interactively (Tutor Mode), decode all jargon, or stress-test what could break?"*

### Mode 2: Socratic SME Tutor (Interactive Mastery Loop)
Turn the user into a genuine SME across the 3–6 building blocks. Levels are **earned, not given**.

1. **Show the Skill Map:** List the 3–6 building blocks with current level (`0/5` to `5/5`).
   - `0` = Unseen | `1` = Recognizes purpose | `2` = Can trace an example | `3` = Can explain in own words (Feynman) | `4` = Can predict what breaks & why | `5` = Can judge tradeoffs & direct changes.
2. **Teach ONE block at a time** using the CRA sequence:
   - **Concrete:** Ground the block in direct physical, spatial, or sensory intuition (motion, flow, containment, angle, force, or everyday action).
   - **Representational:** Show how that physical model maps to simple structure (decisions, loops, quantities, or spatial relationships).
   - **Abstract:** Attach the real technical name and point to the exact file/line in the build.
3. **Ask ONE question at a time.** Never stack multiple questions.
   - Alternate between:
     - *Feynman Check:* "Explain in your own plain words what happens when X occurs."
     - *Trace Check:* "If we pass Y into this step, what comes out?"
     - *Adversarial / Devil's Advocate Check:* "What breaks if Z is missing or doubled?"
4. **Adaptive response:**
   - **If wrong or vague:** Do NOT dump the answer. Give a smaller, narrower scaffolding question that leads the user to spot the gap.
   - **If right:** Raise the block's level by 1, then test one edge case or move to the next block.
5. **Spaced review:** After every 2 blocks, ask one quick recall question from an earlier block.
6. **Save/Resume:** If the user says *"save progress"*, output a compact copy-pasteable `DEMYSTIFY STATE` block with the artifact path, skill map levels, and next block.

### Mode 3: Jargon Decoder (Plain-English Glossary)
Output a clean table translating every technical term, library, or math concept in the build:

| Jargon Term | Physical / Intuitive Mechanism | Exact Role in This Build |
|---|---|---|

### Mode 4: SME Stress-Test (Owner Readiness)
Prepare the user to own, defend, or direct changes to the build:
1. **Top 3 Design Tradeoffs:** What we chose, what we rejected, and what changes if we flip the choice.
2. **Top 3 Failure Modes:** What breaks first in the real world, what symptom the user will see, and how to fix it.
3. **3 Questions an Expert Asks:** The exact diagnostic questions the user can ask any engineer or AI about this system.
