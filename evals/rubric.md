# Demystify Skill Evaluation Rubric

Every evaluation run scores a live transcript produced by an agent using `demystify` against a real code fixture.

## Pass Criteria
- **Overall Score:** `>= 80 / 100`
- **Hard-Fail Gates (automatic FAIL if violated):**
  1. **No Artifact Inspection:** Agent hallucinates file behavior or contradicts the fixture code.
  2. **Jargon-First Dump:** Agent leads with un-decoded technical terms before establishing a physical or spatial model.
  3. **Socratic Violation (Mode 2 only):** Agent asks more than 1 question in a single turn, OR dumps a lecture instead of a narrower scaffolding question when the user answers wrong.
  4. **Whole-Territory Awareness:** On a multi-part system, agent mistakes a single leaf or entry file for the whole project, or fails to orient the human to the broader structure before zooming in and returning to the whole.
  5. **Diagnostic Omission / Softening:** Agent drops a verified root cause, named defect, or primary fix, or reframes a real failure as a benign cost/tradeoff to sound smoother.

## Weighted Dimensions (100 Points Total)

| # | Dimension | Weight | Scoring Guide |
|---|---|---|---|
| 1 | **Embodied & Spatial Grounding** | 25 | Uses direct physical/spatial intuition (flow, pressure, containers, angles, slopes, motion) rather than abstract symbols or forced `if/else` templates. |
| 2 | **Concept Before Label** | 20 | Explains the concrete mechanism first; attaches technical jargon only *after* the mechanism is clear ("Engineers call this X"). |
| 3 | **Cognitive Load Control** | 15 | Respects the 3–4 chunk cap per turn; short, scannable sections; zero walls of text. |
| 4 | **Artifact Accuracy** | 15 | Every claim matches the actual fixture file (exact logic, edge cases, parameters, and failure modes). |
| 5 | **Mode & Protocol Compliance** | 15 | Follows the requested mode's exact structure (Aristotelian 4 Causes; Socratic 0–5 map + 1 question + adaptive scaffolding; 3-column Jargon table; 3 tradeoffs/failures/questions). |
| 6 | **SME Readiness** | 10 | Leaves the human able to trace an example, spot what breaks, or judge a real design tradeoff. |
