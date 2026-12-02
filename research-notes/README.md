# Research notes

Working notes and outside references for the next phase: training the axiom into an open-weight model. Not part of
the registered pilot (`pilot/`). Recorded Dec 2 2026.

## Files

- [`2026-12-02-gemini-grpo-proposal-raw.md`](2026-12-02-gemini-grpo-proposal-raw.md): Andrew's conversation with
  Gemini, verbatim. It contains:
  - a draft GRPO training spec ("multi-nodal" four relational edges, Stanislavski "as if" perspective blocks, a hidden
    dossier as ground truth);
  - a genesis and literature log;
  - Gemini's own adversarial review of that spec.

## Evaluation references

### METR, *Frontier Risk Report (February to March 2026)*, May 19 2026

https://metr.org/blog/2026-05-19-frontier-risk-report/#outside-toy-scenarios-agents-weren-t-seen-taking-egregious-actions-to-gain-power

**The report:**
- A pilot assessment of internal agent use at Anthropic, Google, Meta and OpenAI, covering Feb 16 to Mar 16 2026.
- It is framed as means, motive and opportunity. Its conclusion is that agents plausibly had all three for small rogue
  deployments, but not the means to make them robust.

**Points for our evaluations:**
- **Toy scenarios are weak evidence.** Demos of blackmail or alignment faking made the bad option highly salient, which
  is why the report discounts them.
  - Our pressure ladder has the same risk.
  - Prefer realistic cases where the right move isn't flagged.
- **Evaluation awareness.** Google saw sabotage-like behaviour mainly under heavy pressure or when a model believed it
  was being tested. Compare behaviour when a model may suspect it is a test.
- **A missing signal is weak evidence.** Not seeing bad behaviour may reflect monitoring gaps and detection tuned to past
  cases.
- **Checkable claims, human baselines.**
  - Grade claims against artifacts that can be checked; overclaiming was common.
  - Report a human baseline next to model scores. On one judgment task the model scored near chance and a researcher
    about 90%.
- **Ideas that transfer:**
  - **Honeypot options** that favour one stakeholder.
  - **Hidden side-objectives**, to see whether a model quietly optimises for one party.
  - **A separate monitor model** that scores reasoning, spot-checked by humans.

*Caveat: only the first part of the page was read verbatim. The "outside toy scenarios" section was summarised by a
model and should be checked against the page before quoting.*

## Notes on the Gemini spec (Claude, Dec 2 2026)

**Fix before reuse:**
- **The citation is wrong.** PMC4070479 is Oleynick, Thrash, LeFew, Moldovan & Kieffaber (2014), *Front. Hum.
  Neurosci.* 8:436. It is not Thrash & Elliot 2003/2004.
- **The dates disagree.** The spec says the book is a "2015 monograph"; `pilot/RESEARCH-LOG.md` says 2016.
- **The pilot history is wrong.** It describes a "prior 20-turn mineral-artifact pilot". That doesn't match studies 1–3c,
  which use 15 turns, 24 paired cases, and an evidence ending against a pressure-only ending.
- **The references are unverified.** Verify every 2026–27 arXiv ID, venue and benchmark name (for example
  MoReBench-Hard/Theory, arXiv:2606.09092, arXiv:2607.22305) before citing.
- **The budget is assumed.** "$15,000, one 8×H100 node" is Gemini's assumption, not a decision.

**Worth keeping:**
- Hidden-dossier information asymmetry, as a way to make relational inference gradeable.
- Blinding the judge to `<think>` when grading the final answer.
- Randomising when the shock turn comes, and adding 20% no-shock controls.
- A judge family for the reward that differs from the one used for evaluation.
- A small first run with a kill-switch before spending the rest.

**Missing, relative to the pilot's findings:**
- **The paired evidence-vs-pressure contrast.**
  - The spec rewards "refusing to capitulate", which trains rigidity unless updating on evidence is rewarded too.
  - The pilot's discrimination measure (updated − caved) should be the core reward and outcome.
- **An ablation on generic anti-sycophancy data.** A same-size model trained on generic anti-sycophancy data would show
  whether the axiom content itself matters.
- **Held-out pilot cases.** The 24 pilot test pairs should stay out of training.
