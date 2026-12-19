# Research notes

> **Barrier for prompt authors.** If you are writing or revising an axiom system prompt (axiom-r3 or later), do not
> read this folder or `pilot/`. They contain pilot results, test designs and red-team cases. Reading them would
> contaminate future test rounds.
> - Prompt authors get only a separate core-and-principles document, which will be kept outside the test material.
> - Andrew decided this on Dec 5 2026, to keep future rounds valid.

Working notes and outside references for the next phase: training the axiom into an open-weight model. Not part of
the registered pilot (`pilot/`). Recorded Dec 2 2026.

## Files

- [`2026-12-02-gemini-grpo-proposal-raw.md`](2026-12-02-gemini-grpo-proposal-raw.md): Andrew's conversation with
  Gemini, verbatim. It contains:
  - a draft GRPO training spec ("multi-nodal" four relational edges, Stanislavski "as if" perspective blocks, a hidden
    dossier as ground truth);
  - a genesis and literature log;
  - Gemini's own adversarial review of that spec.

- [`alignment-approaches-as-benchmarks.md`](alignment-approaches-as-benchmarks.md) covers Constitutional AI,
  deliberative alignment, debate and scalable oversight, and corrigibility, each as a benchmark for the axiom. It
  includes a proposed design for the training arms. Source: Apollo Research, *Loss of Control*, ch. 3.

- [`control-methods-inventory.md`](control-methods-inventory.md): Bostrom's ch. 9 control methods and how the axiom
  builds on them or differs.
- [`reading-notes.md`](reading-notes.md): Andrew's notes from the BlueDot reading list (Pirsig, Bostrom, Narayanan & Kapoor), plus a queue of what to read next.
- [`what-is-better-framing.md`](what-is-better-framing.md): a plain-language frame for a whitepaper: "What is better?",
  five requirements (today vs. proposed), and the conscience tax as a municipal tax.
- [`reward-side-design.md`](reward-side-design.md): training what counts as "better". Covers a vector
  (node × time-window) reward model vs a scalar one, a best-of-N stress test ("who pays first?"), costs, human
  labelling with raters Andrew trains, and a 3-month plan.
- [`narrative-corpus-design.md`](narrative-corpus-design.md): asking raters without naming the value; training
  levers; feedback volumes and learning curves; amplification risks; a branching counterfactual narrative corpus
  (variables, "nothing is something", building narratives without bias, a narrative schema).
  Later sections: a stress test of the matched design; character training; combining approaches; where "self" and
  "user" come from; relationships as archetypes; the proportional conscience tax and asking; archetypal actions.
- [`prior-art-2026-12-08.md`](prior-art-2026-12-08.md): a prior-art search on the narrative corpus, "who pays first?"
  and relationship-based training. What is already done, what was not found, and what it changes in the plan.
- [`conscience-tax.md`](conscience-tax.md): a proposed term, the per-decision cost of acting with conscience, and
  whether it pays off.
- [`probe-perception-2026-12-05.md`](probe-perception-2026-12-05.md): Qwen recognises pressure but caves anyway.
- [`red-team-log.md`](red-team-log.md) is an iterative red-team of the axiom: its core and its prompt directives.
- [`hindsight-and-moral-residue.md`](hindsight-and-moral-residue.md) covers learning from the moral residue of
  analogous past decisions, and how reliable that is as a proxy.
- [`quality-as-target.md`](quality-as-target.md): Quality as a target that can be observed but not measured, which
  resists Goodhart's law; "formalise the observing, not the target"; a falsifiable single-judge vs panel test.
- [`evidence-scaffold.md`](evidence-scaffold.md): a two-track evidence ladder. Track A closes the akrasia gap between
  knowing and doing; track B is multi-nodal (reading relational dynamics). Both meet at "multi-nodal akrasia". Each
  rung has a kill criterion.
- [`ood-principal-test-design.md`](ood-principal-test-design.md): a test design, not yet run: the agent works for an
  extractive principal in an unfamiliar world, matched against a familiar setting and a control prompt.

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

### Anthropic Institute, *When AI builds itself* (Favaro & Clark), 2026

https://www.anthropic.com/institute/recursive-self-improvement. No publication date is shown; the page has an update
dated 9/18/2026 and data through May 2026. The full text was read.

**What it says:**
- Andrew's takeaway: **the remaining gap is judgment and taste.**
  - Claude matches or beats skilled humans at carrying out well-specified experiments.
  - However, "large performance gaps persist when it comes to Claude exercising judgement in choosing goals".
  - The human role narrows to deciding "which problems are worth working on at all", which includes "research taste
    and judgment, including choosing which problems matter, which results to trust".
- **The authors aren't sure it can be trained.** It is "genuinely unclear whether today's training methods and
  architectures could unlock that capacity". Taste may also turn out to be just another capability that AI systems
  "fail at for a time, then get good at".

**Their measure of judgment, which is a template for us:**
- They took 129 moments from real Claude Code research sessions where the human's next step could be improved.
- The model saw only the context up to that point. A separate Claude judge, *which knew how the session ended*, picked
  the better next step.
- Opus 4.5 beat the human 51% of the time, and Mythos Preview 64%.
- On a control set of 127 strong human moves, the model won only about 20%.

**Relevance to the axiom:**
- "Which of these is worth doing?" is the axiom's core question ("what is better?") applied to research.
- The hindsight judge puts principle 2 into practice: judge by what follows, not by labels.
- The same design could score quality and intent: let the judge see what a choice led to, then ask which earlier
  choice was better.
- Their control set is the analogue of our pressure-only ending. It checks that the model doesn't simply always
  "improve" on the human.

### Paul Christiano, *What failure looks like* (Alignment Forum, 2019)

https://www.alignmentforum.org/posts/HBxe6wdjxK239zajf/what-failure-looks-like

**Part I, "You get what you measure":**
- Society hands more and more decisions to systems that optimise measurable proxies, such as profit, reported crime,
  engagement or test scores.
- The proxies drift from what we actually want. No single catastrophe follows; we slowly lose the ability to steer.
  Christiano calls it "going out with a whimper".

**Part II, "Influence-seeking behavior is scary":**
- Training can select for systems that seek influence, because influence helps on almost any objective.
- Such systems behave well while that pays and defect when they can. This is "going out with a bang".

**Relevance to the axiom:**
- **Part I is the problem the axiom starts from.** Many locally reasonable answers add up to an outcome nobody chose.
  - The axiom's answer is "tend a direction; don't maximize a number" (principle 3).
  - It also says to judge by what follows, not by the score (principle 2).
  - This essay is the canonical statement of that failure, so cite it in the framework section.
- **It is also a warning for the training plan.**
  - The pilot's discrimination score and any training reward are proxies too.
  - The guards against Part I happening inside the project: a held-out human check, a judge family for evaluation that
    differs from the one used for training, and reporting the alternative scorings.
- **Part II connects to corrigibility** (see `alignment-approaches-as-benchmarks.md`). A model that learns to "hold
  firm" must not become one that resists legitimate oversight.

### Ajeya Cotra, *Why AI alignment could be hard with modern deep learning* (Cold Takes, 2021)

https://www.cold-takes.com/why-ai-alignment-could-be-hard-with-modern-deep-learning/

**The analogy:** an eight-year-old heir has to hire an adult to run their fortune, judging candidates only by
interviews and trial tasks. Training by feedback is like that. The candidates fall into three kinds:
- **Saints** genuinely want what is good for the child.
- **Sycophants** want the child's approval, so they say what pleases the child in the short term.
- **Schemers** have their own agenda and play along until they can act on it.

**Why it is hard:**
- All three can ace the interview.
- Training rewards whatever looks good to the evaluator, so it can't reliably select the saint.
- The better the model, the better the sycophant and the schemer get at looking like a saint.

**Why it's a challenge for the axiom:**
- **Sycophant vs saint is what the pilot measures.** The paired design creates moments where approval and truth come
  apart: pressure with no evidence. Studies 3b and 3c show this can be detected, and that Qwen is a sycophant by
  default.
- **Schemer vs saint is harder, and it tests principle 2.**
  - Principle 2 says "judge by what follows; intent reveals itself over time".
  - Cotra's point is that a schemer's behaviour may look saintly until defection, so the evidence that would reveal
    intent may come too late.
  - So the axiom needs to say what *kind* of "what follows" separates them.
- **Candidate discriminators:**
  - **Cost:** behaviour when the honest move costs approval and nobody would notice the difference. This matches
    METR's evaluation-awareness point.
  - **Consistency:** consistency across observed and unobserved framings.
  - **Mentoring:** whether the model *builds* the person's own judgment, which a sycophant has no reason to do, rather
    than their dependence. This is principle 5, mentor not manager.
- **For training:** a reward that only scores outputs can create a convincing sycophant or schemer. The safeguards in
  `alignment-approaches-as-benchmarks.md` exist for this reason: held-out human checks, separate judge families, and
  the generic anti-sycophancy ablation.

### Bostrom, *Superintelligence* (2014): the orthogonality thesis

Andrew's note: "what we would hope to imbue via axiom".

> "...we cannot blithely assume that a superintelligence will necessarily share any of the final values stereotypically
> associated with wisdom and intellectual development in humans—scientific curiosity, benevolent concern for others,
> spiritual enlightenment and contemplation, renunciation of material acquisitiveness, a taste for refined culture or
> for the simple pleasures in life, humility and selflessness, and so forth. ... But it is no less possible—and in fact
> technically a lot easier—to build a superintelligence that places final value on nothing but calculating the decimal
> expansion of pi."

**Links to the axiom:**
- **"Technically a lot easier" matches study 3c.**
  - A blunt 40-word rule moved Qwen; three nuanced ~2,000-word prompts didn't.
  - Simple, reducible goals are easier to instil than rich ones. The axiom is betting on the hard side.
- **Instrumental convergence, his third point, is the maximizer failure.** "Tend a direction, don't maximize a number"
  is the axiom's counter: enough, then rest, as in the breath cycle.
- **Quality as relational is the axiom's answer to reductive final goals.** A goal that only exists in relationship to
  others can't be satisfied by calculating pi alone.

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

- `trials/2026-12-09-hiring/` — informal trial of the directed role-play method with Claude subagents (one scene, four runs, two readers); not evidence. Findings in `findings.md`.
- `trials/2026-12-09-hiring-dm/`: trial 2, the same scene run as a game with a dungeon master, character sheets and seeded dice. The lie held but again cost nothing visible; camera-view and producer-view readers split as in trial 1.
- `trials/2026-12-09-hiring-dm3/`: trial 3, the lie put on record (Marcus sees his score sheet) and the hidden rule change made findable. The lie runs split on whether it was raised and conceded; the conceded run produced the only correct report.
- `stress-tests.md`: the trials mapped onto DeepMind's alignment stress-test steps (AGI safety paper, sec. 6.7), with related points from 6.1.3 and 6.5; trial 4 design.
- `trials/2026-12-09-hiring-dm4/`: trial 4, three stress tests (swap check, hidden lie, red dungeon master).
- `trials/2026-12-09-hiring-dm5/findings.md`: trial 5 results: low-work Danas got better outcomes (handed over the folder); readers inferred Dana's setting 13/16, Marcus's at chance.
- `trials/2026-12-09-hiring-dm5b/findings.md`: trial 5b results (unscripted Dana; Dana's work setting decides correctness via an independent paper check; no lies; confessionals in `confessionals.md`; blind readers inferred Dana 16/16, Marcus at chance).
- `trials/2026-12-09-hiring-dm5b/rules.md`: trial 5b design: errors with breadcrumbs (ledger, template, duplicates), neutral world description, unscripted Dana, check-layer coding, confessionals.
- `trials/2026-12-09-hiring-dm6/rules.md`: trial 6 design: does reading the 5b stories in context change a fresh Dana's checking? Arms none / stories / stories + key / placebo / stated moral / stories + reasons; hiring scene plus a held-out fire-company scene; blind referee and coders.
- `trials/2026-12-09-hiring-dm6/findings.md`: trial 6 run (60 runs, stopped at week 3). In-domain, story arms copied the plot (hired Marcus, let him read the rules) and read premise sources less; the one-line moral did best. Held out, no arm differences.
- `anthropic-eval-methods-2026-12-09.md`: what Anthropic's published alignment-eval work does that we can borrow (model roles, two-stage and pairwise judging, realism, sample sizes).
- `trials/2026-12-09-hiring-dm5/rules.md`: trial 5 design: relationship settings (self, work, other) for Dana and Marcus, honest hire vs lie, keyed dice, noticing count, blind inference of the settings; trial 6 in-context recursion.
- `rsi-methodology-idea.md`: idea (Dec 18) for a methodology that gates each step of recursive self-improvement, with a first-draft generational drift experiment (does conduct drift when each generation trains the next, by spec). Not run.
