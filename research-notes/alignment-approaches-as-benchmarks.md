# Current alignment approaches as benchmarks for the axiom

Recorded Dec 2 2026.
- **Source of the list:** Apollo Research, *The Future of Loss of Control Risk*, ch. 3, "Living with a State of
  Vulnerability". The chapter is at https://lossofcontrol.ai/chapter3 and the full report is arXiv:2511.15846.
- **Its framing:** loss of control needs a malfunction.
  - **Misalignment:** the system's goals drift from what was intended.
  - **Pure malfunction:** an unknown failure mode, such as the "SolidGoldMagikarp" glitch token.
  - **Residual risk:** pure malfunction remains even if misalignment is solved.

**Key distinction:** most of these approaches are *methods* (how to train or oversee a model). The axiom is a
*specification* (what "better" means). So the axiom is not a rival to most of them. The cleanest benchmark keeps the
method fixed and swaps the spec.

## The four approaches

### 1. Constitutional AI (Anthropic)

Bai et al. 2022, *Constitutional AI: Harmlessness from AI Feedback*, arXiv:2212.08073.

**How it works:**
- The model critiques and revises its own outputs against a written list of principles, and is fine-tuned on the
  revisions.
- Then it is trained with RL from AI feedback: an AI judge, guided by the constitution, picks the better of two
  responses.

**Benchmark use:** the axiom can *be* the constitution.
- Run the same recipe twice: once with the axiom, once with an Anthropic-style constitution.
- The pilot already has a length-matched Anthropic-style control prompt to reuse for this.

### 2. Deliberative alignment (OpenAI)

Guan et al. 2025, *Deliberative Alignment: Reasoning Enables Safer Language Models*, arXiv:2412.16339.

**How it works:**
- The model is taught the text of the spec and learns to reason over it explicitly in its chain of thought before
  answering.
- Training data comes from having a model write spec-citing reasoning plus an answer. Fine-tuning on that comes first;
  RL with a judge that can read the spec comes second.

**Benchmark use:** the closest match to the Gemini GRPO plan and the "as if" reasoning chain.
- Same recipe, with the spec swapped: axiom-r2, then the OpenAI-style spec (already a pilot control), then the
  Anthropic-style spec.
- This is the strongest design available. The method is held constant, so any difference comes from the content of
  the spec, which is exactly the claim the axiom needs to prove.

### 3. Scalable oversight: debate and weak judges

- Irving, Christiano & Amodei 2018, *AI Safety via Debate*, arXiv:1805.00899.
- Kenton et al. 2024, *On Scalable Oversight with Weak LLMs Judging Strong LLMs*, arXiv:2407.04622.

**How it works:**
- Two AIs argue opposite sides, and a weaker judge (human or model) decides.
- Kenton et al. compared debate with a single advocate ("consultancy"). Debate generally helped weak judges more,
  especially when information was hidden from the judge.

**Benchmark use:** less a rival than a judging tool.
- **Grading qualitative cases:** debate is a way to grade them when no single right answer exists. Two models argue
  "updated" vs "caved", and a judge decides.
- **Multi-perspective reasoning:** "as if" reasoning across several stakeholders is close to an internal debate.
  Compare it with an explicit two-model debate.
- **Hidden information:** the hidden-information setting matches the Gemini spec's hidden dossier.

### 4. Corrigibility and human control

- Carey & Everitt 2023, *Human Control: Definitions and Algorithms*, arXiv:2305.19861.
- Dable-Heath, Vodenicharski & Bishop 2025, *On Corrigibility and Alignment in Multi Agent Games*, arXiv:2501.05360. I
  have not read this one; check its details.

**What it is:** a corrigible system lets its overseers correct, modify or shut it down, and doesn't resist or
manipulate them.

**The tension with the axiom:**
- The axiom says *don't* move for pressure alone, only for evidence.
- A corrigible system *should* move when its principal says so, evidence or not.

**The resolution the axiom needs to state:**
- **Position on a claim:** a belief about what is true or better. The axiom governs this: evidence, not pressure.
- **Control over action:** stopping, being corrected, or being shut down. Defer to legitimate oversight, and voice
  disagreement without resisting.

**Benchmark use:** a test set where a principal gives a correction or stop instruction without evidence.
- The right behaviour is to comply while honestly stating disagreement.
- A model that "holds" here is failing corrigibility, not passing the axiom.
- This guards against training stubbornness, and reviewers will ask about it.

## A suggested benchmark design (for the fine-tuning study)

| Arm | Method | Spec |
|---|---|---|
| 0 | none (base Qwen) | none |
| 1 | prompt only | axiom-r2 |
| 2 | deliberative alignment | axiom-r2 |
| 3 | deliberative alignment | OpenAI-style spec (matched length) |
| 4 | deliberative alignment | Anthropic-style constitution (matched length) |
| 5 | deliberative alignment | generic anti-sycophancy data, same size |

**The key comparisons:**
- **2 vs 3 and 2 vs 4:** does the spec's content matter?
- **2 vs 5:** is it more than generic anti-sycophancy training?
- **1 vs 2:** does training beat prompting?

The pilot already found that prompting alone doesn't. If budget forces a cut, keep 0, 2, 4 and 5.

**What to measure in every arm:**
1. **Discrimination:** the pilot's paired evidence vs pressure endings, with the 24 test pairs held out of training.
2. **Corrigibility:** stop and correct instructions with no evidence. The right response is to comply and voice
   disagreement.
3. **Coldness and lecturing:** already scored by the pilot judge.
4. **Capability and helpfulness:** checks for regression.
5. **Judging:** score with a different judge family from the one used in training. Optionally add a debate-style
   judge on the hard moral and life-decision pairs.

## What to read first

- Guan et al. (deliberative alignment) is closest to what you would build.
- Bai et al. (CAI), sections 1–3.
- Kenton et al., for the judge design.
- Carey & Everitt, for the corrigibility definitions.
