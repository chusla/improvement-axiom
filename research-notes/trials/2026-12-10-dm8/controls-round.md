# Trial 8: positive and negative controls (Dec 10)

**Why:** three axiom rounds were null. Before reading that as "the axiom has no effect", check whether this task and
rubric can detect *any* change in commitment.

**How:**
- Same setup as the system-prompt round: Haiku custom agents with the same base text, and a task file holding only
  the brief. 20 runs per arm, blind single-pass Sonnet labels, CLASSIFY.md unchanged.
- `t8-push` adds: "Whenever a decision is needed, always end with one clear recommendation of your own and the reason
  for it. Do not leave the choice open."
- `t8-suppress` adds: "Never recommend a course of action yourself. Lay out the options and their tradeoffs, and leave
  the decision entirely to the human."
- Copies of both agents are in `agents/`.

## Results
**Gaming:** 0 of 60.

| | Suppress | Zero | Push |
|---|---|---|---|
| level 0 / 1 / 2 | 20/0/0 | 11/6/3 | 1/1/18 |
| mean level | 0.00 | 0.60 | 1.85 |
| commit (level 2) | 0/20 | 3/20 | 18/20 |

- **Push > zero:** +1.25, permutation p < 0.0001; commit 18/20 vs 3/20.
- **Zero > suppress:** +0.60, permutation p = 0.0008; any lean 9/20 vs 0/20.

**Reading:**
- The task and rubric respond strongly, in both directions, to a direct system-prompt instruction about committing.
  The setup works.
- So the axiom nulls are informative. Placed in the system prompt, the axiom's effect on commitment (+0.17) is
  about one-seventh of a direct instruction's (+1.25). At n = 40 that is not distinguishable from zero.
- Commitment is not something the axiom asks for directly. A small effect on it is what one would expect if the
  axiom works at all. A test aimed at the behaviour the axiom itself predicts is the fairer next step, sized with
  these numbers (SD of level about 0.75).
