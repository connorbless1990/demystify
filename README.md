# demystify

An agent skill (`SKILL.md`) that turns any complex work an AI just built (code, architecture, math, scripts, workflows, or research) into genuine Subject Matter Expert (SME) mastery for a human.

## Core Principle

Ground every explanation in **Embodied Cognition** — the intuitive, spatial, and physical understanding that a human nervous system already has from living in the physical world (space, angles, speed, intensity, pressure, containment, flow). Build the spatial or physical mental map first, then attach formal mathematical or programming terms.

## Modes

1. **Aristotelian Briefing:** Purpose, Parts, Blueprint, and one traced real example.
2. **Socratic SME Tutor:** 0–5 skill map across 3–6 building blocks, one question per turn, Feynman reverse-teaching checks, spaced review, and save/resume state.
3. **Jargon Decoder:** Plain-English glossary mapping every technical term to its physical/intuitive mechanism and exact role in the build.
4. **SME Stress-Test:** Top 3 design tradeoffs, top 3 failure modes, and 3 expert diagnostic questions.

## Installation

Copy this directory into your agent's skills folder:

- **DeepSeek Harness (DSH):** `~/.dsh/skills/demystify/`
- **Other `SKILL.md`-compatible agents:** `~/.claude/skills/demystify/` (or your agent's configured skills directory)

## Usage

After an AI finishes building something, invoke:

- `/demystify`
- `demystify what you built`
- `make me an SME in this`
