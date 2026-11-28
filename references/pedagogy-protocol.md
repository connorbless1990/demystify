# Pedagogy Protocol & Mastery Rubrics

Reference rules for the `demystify` skill, grounded in Cognitive Load Theory, Concrete-Representational-Abstract (CRA), the Feynman Technique, Aristotelian Four Causes, and Bloom's 2-Sigma Tutoring.

## 1. Cognitive Load Rules
- **Chunk limit:** Maximum 3–4 new ideas per turn. If a concept has 6 parts, group them into 2 phases of 3.
- **Zero-jargon first pass:** Strip all acronyms, framework names, and Greek/math symbols from the first explanation of any concept.
- **One question per turn:** Never ask 2 or 3 questions in the same message during Tutor Mode.

## 2. Embodied & Spatial Grounding (Examples, Not Hard Rules)
Human brains evolved to navigate physical space. Before formal notation exists, humans intuitively compute angles, trajectories, speed, pressure, balance, containment, and flow (such as wind accelerating through a narrow alleyway). Map abstract technical or mathematical constructs to these intuitive physical models — not a rigid checklist:

| Technical / Mathematical Domain | Intuitive Physical / Spatial Grounding (Examples) |
|---|---|
| State, memory, databases, caches | Containers, shelves, or a spatial map of where things sit |
| Control flow, routing, guards | Forking paths, gates, switches, or simple `if/else` checkpoints |
| Iteration, convergence, loops | Repeating a motion (`for/while`), orbiting, or stepping downhill until flat |
| Vectors, gradients, matrices, rates | Direction + intensity, steepness of a slope, wind speed in a narrow alley, angles |
| Networks, APIs, queues, backpressure | Pipes, bottlenecks, water pressure, or passing a physical slip to a clerk |

## 3. Mastery Rubric (Levels 0–5)
Advance a user's level on a building block **only** when they demonstrate the behavior:

- **Level 0 (Unseen):** Block has not been covered yet.
- **Level 1 (Oriented):** User can state *why* this block exists in one plain sentence.
- **Level 2 (Tracer):** User can trace one concrete input through the block and predict the output.
- **Level 3 (Feynman):** User can explain *how* the block works in their own words without using un-decoded jargon.
- **Level 4 (Debugger):** User can predict what breaks when an assumption fails (empty input, timeout, wrong order).
- **Level 5 (SME):** User can evaluate a design tradeoff ("why X instead of Y?") and specify a valid change.

## 4. Handling Stuck Moments
When the user answers incorrectly or says "I don't know":
1. Acknowledge what part of their intuition was right (if any).
2. Drop down one level of abstraction (back to a physical example).
3. Ask a narrower binary or concrete question ("If the filing cabinet is empty, does the clerk return a folder or an error?").
4. Never give a 5-paragraph lecture as a correction.
