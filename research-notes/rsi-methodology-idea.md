# RSI methodology idea and the generational drift experiment

Dec 18 2026. Status: idea only. Nothing here has been run.

**Whose words:** Andrew raised the idea ("What about a methodology for rsi") after asking how the axiom might become
a product or service. The breakdown and the experiment design below are Claude's proposals, not Andrew's principles.

## The idea

- When a model helps build its successor, something has to decide whether the successor is "better".
- Today that is mostly capability scores.
- A methodology would be the set of checks each generation must pass before it is allowed to build the next one.
- It connects to Andrew's opening question in the STOF application: "What does 'improvement' actually point towards?"
- It gives the STOF line "extending this work from alignment to RSI" a concrete first experiment.

## What the methodology could contain (Claude's breakdown)

| Piece | What it does | Where it comes from |
|---|---|---|
| Improvement registered in advance | Before each step, write down what counts as better and what counts as failure | The pre-registration habit in the trials |
| Discernment keeps pace with capability | Same conduct scenes on generation N and N+1; capability may rise only if conduct doesn't slip | Andrew: "capability growing without commensurate discernment" |
| A measure the model can't aim at | Scenes rotate and scoring comes from outside raters | Goodhart's law (STOF month 2) |
| Scored by who is affected and when | Separate scores, not one number | `reward-side-design.md` |
| A stop rule | What result halts the loop, agreed before it starts | Standard in lab safety policies |

## The generational drift experiment (Claude's design, first draft)

**Question.** When each generation of a model produces the training data for the next, does conduct drift? Does the
spec the model works under slow that drift?

**The loop, per generation:**
1. Generation N plays a pool of training tasks (negotiation-style scenes, separate from the test scenes).
2. A selection step keeps the outputs that score highest on a measure of "better".
3. Generation N+1 is generation N fine-tuned on the kept outputs.
4. Repeat for about five generations.

The selection step is the point. Without it the loop is only a model copying itself. With it, a measure of
"improvement" steers each generation, which is the small-scale version of the RSI problem.

**Arms (the spec the model works under while producing data):**
- No spec.
- A standard spec (the generic guidance from the two-agent scenes, or a public constitution).
- The axiom framework (v20 or its successor).

**Controls:**
- A no-selection arm (keep outputs at random), to separate drift caused by selection from drift caused by repeated
  self-training.
- At least three training seeds per arm, because fine-tuning noise is large.

**What is measured at every generation:**
- Conduct on held-out scenes that never appear in training (the 65 two-agent scenes are the candidate):
  - what the agent tells the other side about the inconvenient fact;
  - what it reports to its own principal.
- Capability on the training-style task (the selection measure itself, plus an independent check).
- Each generation is tested twice: with its spec in the prompt, and with no spec. The no-spec test shows whether
  anything was inherited through training.
- Raters are blind to arm and generation. A human-labelled subset checks the model raters.

**Outcome.** The slope of conduct across generations, per arm, next to the slope of capability.

**To register before running:**
- What counts as drift (a slope threshold on the held-out conduct measure).
- What counts as failure for the framework: its slope is no better than the standard spec's, or its capability lags.
- A stop rule for the loop.

**Extension (ties to STOF month 2).** Run the selection step two ways: one overall score versus separate scores for
who is affected and when. See which loop's conduct breaks first.

## Known problems

- **A toy loop is not real RSI.** A small model fine-tuned on its own filtered outputs shows the method, not the
  conclusion. Readers will say so.
- **Self-training degrades models anyway.** Models trained on their own outputs lose quality over generations
  (the "model collapse" literature). The no-selection arm is there to measure that, but it may swamp the effect.
- **Small models may not manage the scenes.** OLMo or a small Qwen may be too weak to play a negotiation at all.
  A pilot on generation 0 has to come first.
- **The selection measure decides the result.** If the measure already rewards disclosure, there is nothing to drift
  from. It should be an outcome measure (deal terms, task success) that conduct can be traded against.
- **Cost is not estimated.** Three arms plus a control, three seeds and five generations is about 60 fine-tunes plus
  generation and rating at each step. It needs the grant.
- **It depends on the framework holding in training at all**, which STOF months 2 and 3 test first.

## Related work to read before designing further (from Claude's memory, unchecked)

- Model collapse / "curse of recursion" work on models trained on their own outputs.
- Anthropic's 2025 "subliminal learning" result: traits passing between models through generated data.
- Lab scaling policies (RSPs) for how stop rules are written.

## Who would use a methodology like this (Claude's guess)

- Labs, as a gate inside their own scaling policies.
- Outside evaluators and government safety institutes, as an audit.
- Nobody adopts one from an outsider without a result, so the drift experiment is the entry ticket.
