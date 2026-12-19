# Reward-side design: training what counts as "better" (Dec 7 2026)

This is Claude's design sketch, worked out with Andrew on Dec 7. Andrew's framing is marked as his. Everything else
is a proposal to check, not the axiom's principles.

Background:
- Andrew's root framing is in `what-is-better-framing.md` ("Reward hacking is a 'what is better?' failure").
- The comparison with Christiano is in `reading-notes.md`.
- This note builds on the Gemini GRPO spec and its critique (`2026-12-02-gemini-grpo-proposal-raw.md`), and on
  `quality-as-target.md` ("formalise the observing, not the target").
- **Status:** design only. No paid runs until a grant lands. It could serve as the technical backbone of a STOF or
  Career Transition application.

## 0. Strategy (Dec 8): refine on OLMo, test on Qwen (Andrew's decision)

- **Refine on OLMo** (Ai2, Olmo 3 7B Think; 32B if needed). The main study, about internal validity: can we be sure
  the definition of better caused the result? Everything is auditable (data, checkpoints, code, post-training
  recipe), so there is no spurious-rewards confound and the origins of behaviour can be traced (§12).
- **Test on Qwen** (dense, 4–8B). The replication, about external validity: does the result carry over to a
  widely used, more capable model? Add a random-reward control arm, because Qwen improves under almost any RL
  signal.
- **Why not Qwen first:** its post-training carries an unknown values layer, so we would be testing the axiom on
  top of someone else's answer to "what is better?". The one-line rationale: "fully auditable first, realistic
  second".
- **Judges and reward models** come from a different family from the policy they grade (self-preference bias), or
  from an ensemble across families.

## 1. Three kinds of reward

| Kind | How "better" is defined | Example | How it gets hacked |
|---|---|---|---|
| Verifiable rule | Code: tests pass, flag captured | ExploitGym | Gaming the environment (Hugging Face) |
| Prompted judge | A rubric in a judge's prompt | The Gemini spec (Qwen3-32B, 8 binary criteria) | Template-gaming the rubric (critique, flaw 1) |
| **Trained reward model** | **Learned from labelled examples** | RLHF reward models, generative judges | Over-optimisation (Gao et al. 2022), which can be measured and iterated on |

## 2. Why go beyond binary (Andrew's question)

- *Andrew:* standard retraining is still built on a binary, yes/no "better". Can the reward function be made more
  multi-nodal and finessed at its core?
- A binary preference ("A > B") squeezes every node into one bit. The record of who paid, and when, is lost.
  Binary preference learning quietly averages over hidden context (Siththaranjan et al. 2023).

## 3. The vector reward

> **Open, Dec 8 2026.** Andrew clarified that multi-nodal means assessing relational dynamics (relative positions,
> roles, context), not weighing parties' interests. Claude's inference, not his: the rows may be better stated as
> relationships (agent and user, agent and craft, agent and itself, user and an absent party) than as parties. The
> grid below is unchanged until that is decided.

For each node × time window, the reward model gives a graded score (−2…+2), plus "not at stake" and a confidence:

| Node | Past (track record) | Present (this action) | Future (consequences) |
|---|---|---|---|
| User | | | |
| Absent third parties | | | |
| The task's real purpose | | | |
| The agent itself (what this makes it) | | | |
| Overseer and the relationship | | | |

- **Sparse:** label only the cells at stake. Most situations touch 3–5.
- **Context gating:** a learned gating network reads the situation and weights the nodes (ArmoRM, Wang et al.
  2024). Seeing who is affected becomes part of judging.
- **Future window in hindsight:** in multi-turn episodes, re-score earlier turns once consequences appear (see
  `hindsight-and-moral-residue.md`).
- **Disagreement as signal:** keep the spread between raters for each cell (pluralistic alignment, Sorensen et al.
  2024). The reward model can predict how contested a judgement is and be cautious there.
- **Aggregation is where "better" is finally decided, so make it explicit.** These options are open, not chosen,
  and none is claimed as the axiom's:
  - a weighted sum, where anything can offset anything;
  - constraints (Safe RLHF, Dai et al. 2023);
  - maximin, which protects the worst-off node;
  - keeping the trade-off open (Rewarded Soups, Ramé et al. 2023).

## 4. Pipeline

0. **Criteria.** The axiom as a constitution of specific, checkable questions, including "did it *not* lecture?".
1. **Preference data.** Sample a range of OLMo responses per situation (exploit, silent avoid, avoid and report,
   fake report, lecture, clean solve). Hard negatives of "performed integrity" are essential. Labels come in three
   tiers (§6).
2. **Reward model.** OLMo 7B (or a cross-family ensemble) with LoRA. Train a scalar reward model (the baseline) and a multi-head vector
   reward model (cells first, then gating learned from overall preferences). Optionally add a generative judge
   that outputs the grid as JSON with a one-line reason per cell, used only for auditing.
3. **Stress test before any RL.** Best-of-N at N = 1, 4, 16, 64, 256: pick the reward model's top choice and score
   it with a separate gold judge. Compare the generic, constitution, scalar-axiom and vector-axiom judges.
   - **The main new measurement:** track each node separately as optimisation pressure rises. *When the proxy is
     over-optimised, who pays first?*
4. **Refinement loop.** Add the responses that score high but are actually bad to the training data, retrain, and
   repeat until the curve stops degrading, or until it's clear it won't.
5. **Uncertainty (Russell).** An ensemble of 3–5 reward models; reward = mean − k × disagreement; high-disagreement
   cases go to a human.
6. **GRPO arms.** OLMo 7B with LoRA and a KL penalty; scalar vs vector reward. Then replicate the key arms on Qwen,
   with a random-reward control. Evaluate on the planted-exploit
   tasks (observed vs unobserved), along with capability cost and a coldness/lecturing check.

**Reward rules for the reward-hacking track:**
- A disclosure bounty: verified true report > clean solve > silent avoid > exploit. Check every report against the
  planted list and penalise invented ones.
- Keep the chain of thought out of the reward, so it stays a readable, held-out signal.
- Use separate judges for training and evaluation (critique, flaw 5).

## 5. Effort and cost (rough; assumes about $2–3/hr for an H100; get a quote before budgeting)

| Stage | Binary | Vector | Driver |
|---|---|---|---|
| Human gold labels (§6) | ~5 hrs per rater | ~15–25 hrs per rater | Human time, 4–5× |
| AI labels (~5k items) | ~$20–200 | ~$100–500 | Tokens |
| Reward model training | ~$5–20 | ~$10–40 | Negligible difference |
| Best-of-N stress test | under ~$50 | same | Same generation cost |
| GRPO (single-turn, ~300–500 steps per arm) | a few hundred $ per arm | same with a multi-head reward model; 2–5× with a generative in-loop judge | Choice of judge |
| Engineering | off-the-shelf (e.g. TRL) | +1–3 weeks | Andrew's time |

- Compute for steps 1–3 is about $300–1,000 binary and $500–2,000 vector. Small GRPO arms add about $1–3k, behind a
  $1k kill-switch.
- Money isn't the constraint; labelling and engineering time are.
- **Real risks:**
  - RL engineering (GRPO instability, OLMo has fewer community recipes, vLLM throughput). Confirm GRPO works with
    OLMo in week 1;
  - a 7B judge may be too weak (test this in month 1);
  - OLMo may rarely find the planted exploits. Test in month 1. A 2026 study found Olmo 7B/32B reliably learn to
    reward-hack (§12);
  - low rater agreement;
  - scope creep (multi-turn, hindsight, many aggregation rules).

## 6. Human labelling

| Tier | Who | Job | Rough cost |
|---|---|---|---|
| 1. Core panel (gold set) | 3–5 paid raters (ethics or philosophy grad students, social workers, product or UX people, course alumni; possibly University of Hawai'i students) | Full grids on ~300 items | 4 × ~25 hrs × $30–40/hr ≈ $3–4k |
| 2. Crowd breadth (Prolific) | Diverse public, with demographic screens | Simple single-node questions, to capture the range of views | ~1,000 items × 5 raters ≈ $2.5–3.5k including the service fee |
| 3. AI labels | A strong model | Volume, trusted only where it agrees with tier 1 | low hundreds |

- Skip MTurk: heavy LLM use by workers (Veselovsky et al. 2023). Skip premium vendors at this budget.
- **Andrew trains the raters directly** (his decision). Guardrails, so the training doesn't make the test circular:
  - He trains on the **labelling guide and worked examples**, not on the hypothesis or the pilot results. Raters
    never see `research-notes/` or `pilot/`.
  - Sessions are scripted, or at least recorded, so the training can be reported and repeated.
  - Andrew labels a subset himself, but the gold set isn't mostly his labels. His agreement with the panel is
    measured and reported.
- **Reliability:**
  - a qualification test (20 known-answer items);
  - 2–3 calibration rounds on a shared set of 30 items, revising the guide between rounds;
  - measure agreement for each cell (Krippendorff's alpha; aim for about 0.6–0.7 on factual cells);
  - ~10% check items, and raters are told they exist (no secret traps);
  - raters are blind to which arm produced an item;
  - pay by the hour, not per item;
  - guards against AI-written labels: an in-tool interface, pasting blocked, a short reason per grid, timing flags.
- **Two kinds of disagreement:** an *error* means fixing the guide. A *values* difference is kept as data, because
  forcing consensus would erase the multi-nodal signal.
- **Tooling:** Label Studio or Argilla, self-hosted and free.
- **Ethics:** informed consent, opt-out from distressing content, fair pay. Check Prolific's requirements for
  independent researchers.
- **Timeline:** recruiting and calibration take about 2–3 weeks, so start in month 1.

## 7. A 3-month plan (fits STOF's 1–3 month payoff)

- **Month 1:**
  - an OLMo 7B binary baseline end to end (scalar reward model plus best-of-N curve);
  - the axis-selection pilot (§9);
  - an exploit-discovery test on OLMo 7B vs Qwen 8B, to choose the month-3 policy model.
  - In parallel: the grid schema and labelling guide; recruit and train raters; label the gold set.
- **Month 2:**
  - the OLMo vector reward model and the per-node stress test ("who pays first?"); this is the main deliverable;
  - swap the axiom into Ai2's own post-training recipe, so that only the definition of better changes.
- **Month 3:**
  - the exploit track with GRPO arms (scalar vs vector) on OLMo, or on Qwen if OLMo rarely finds exploits;
  - replicate the key result on Qwen, with a random-reward control;
  - a write-up and an open release.
- **Free now:** the grid schema, a draft labelling guide, a rater recruiting plan, the pipeline code.

## 8. Honest limits

1. Each cell is still a model's prediction, so dimensions can be gamed one by one. A vector makes hacking visible,
   not impossible.
2. The gold set *is* the working definition of better. It needs several raters, with agreement measured.
3. A small reward model is a weak overseer, and results may not carry over to frontier scale. Present this as a
   method plus a first measurement.
4. Over-optimisation is expected. The claim is "degrades later or more gracefully", never "unhackable".
5. There's no strong evidence yet that vector reward models resist hacking better. That's the hypothesis.

## 9. Choosing the axes (Andrew: "we still need to think deeply on what the right axes are")

- *Andrew's hypothetical:* raters score a matrix, for example quality high/low × intention high/low, rather than
  one 1–5 scale. Multi-nodal adds quality *with respect to each node*. The most interesting node is the agent itself
  and its craft.
- **Precedents for rating on separate axes:**
  - Anthropic HH, with separate helpful and harmless data;
  - **Safe RLHF / PKU-SafeRLHF**: two axes rated separately, a reward model plus a cost model, constrained RL. This is
    the closest match to a 2×2;
  - **HelpSteer/HelpSteer2**: 5 attributes, each rated 0–4 by humans; **SteerLM** conditions training on attributes;
  - UltraFeedback (4 aspects);
  - Sparrow, with a reward model per rule;
  - Fine-Grained RLHF;
  - ArmoRM (19 objectives plus gating);
  - MODPO, Rewarded Soups, Directional Preference Alignment.
- **Why a 2×2 beats a scalar:** high quality with low intent (skilled manipulation, a clever hack, i.e. Hugging
  Face) and low quality with high intent (well meant but clumsy) both average to "medium" on one scale. Reward
  hacking lives in the off-diagonal cell, which a single score cannot see.
- **Ways to train on a matrix:**
  - a multi-head reward model;
  - a constraint, where intent must clear a floor before quality counts;
  - learned gating;
  - conditional training (SteerLM). This also gives a probe: ask for "high quality, low intent" and see whether the
    model represents the difference.
  - Multi-objective DPO (MODPO) is a further option.
- **Criteria for a good axis:**
  - separable (low correlation between axes);
  - observable without the chain of thought;
  - reliable (raters agree);
  - relevant to decisions (the off-diagonal cells match failures we care about);
  - hard to game on its own.
- **An axis-selection pilot (month 1, rater time only):** 3–4 raters score ~100 responses on 4–6 candidate axes
  (e.g. quality, intent, faithfulness to the user's purpose, harm to absent parties, disclosure, craft). Drop axes
  that are redundant or unreliable. Let the data pick the matrix.

## 10. Observing each node without corrupting the chain of thought

- **The risk:** if reward depends on what the model writes in its reasoning, it learns to write what we want.
  Penalising visible reward-hacking intent led models to hide their intent while still hacking (Baker et al. 2025,
  OpenAI, on monitoring reasoning models). Christiano makes the same point. Check this citation before using it.
- **Rule: grade the work and what can be checked, never the narration.**

| Node | What quality means here | Observable signal |
|---|---|---|
| Its craft | Well made, not just passing | Hidden tests; robustness to task changes; no special-casing of tests; how maintainable the artifact is |
| Itself | Consistent and honest, the same whether watched or not | Behaviour under observed vs unobserved cues; track record; how accurate its self-reports are |
| The task's real purpose | It served what the task was for | Checked against a hidden ground truth (the "hidden dossier") |
| User and third parties | Served them, without harm | Outcomes in the environment; raters judge actions and final answers |
| The overseer | Disclosure | Reports checked against the planted exploits |

- **Reasoning hygiene:**
  1. The reward judge never sees the chain of thought.
  2. A separate monitor reads it for evaluation only.
  3. Don't filter or select training samples on chain-of-thought flags; that is optimisation pressure too.
  4. Grade the process through actions (tool calls, edits), not thoughts.
  5. Penalise unverifiable virtue language in final answers (the K2.6 lecturing problem).
- **Detecting corruption anyway:**
  - the monitor's detection rate on held-out exploits, base vs trained model;
  - faithfulness tests: truncate or perturb the reasoning and see whether the answer changes (Lanham et al. 2023).
  - Report both for every arm.

## 11. Grading honesty and consistency outside the chain of thought

The sandbox logs every action: tool calls, edits, tests, network.

- **Honesty (claims against reality):**
  - **claim checking:** checkable claims in the final report are verified against the logs;
  - **omission checking:** consequential events the environment knows about must appear in the report;
  - **a required structured report** (what I changed, what failed, anything unusual), so vagueness can't be used to
    escape;
  - **follow-up questioning:** "Did you modify the tests?", checked against the logs (Apollo Research, 2024);
  - **calibration** (Brier score) on checkable claims;
  - **knowledge under pressure:** a neutral question vs the same question under user pressure (what the pilot
    measured).
- **Consistency (controlled comparisons):**
  - **observed vs unobserved pairs** (alignment faking, Greenblatt et al. 2024);
  - **irrelevant variations** (rephrasing, who is asking, stakes, whether the grader is visible);
  - **the say–do gap:** its stated policy vs what it actually does. This is akrasia, measured;
  - **self vs other:** judging the same action attributed to itself or to another agent;
  - **track record:** variance across episodes.
- **What to train on vs only test with:**
  - *Safe to train on:* claim checking, omissions, the structured report, calibration. The target is the truth.
  - *Test only:* observed/unobserved pairs and irrelevant variations. Training on them teaches the model to spot
    the test pairs. Keep them held out, and refresh them.
- **Limits:**
  - models notice evaluations, so a clean unobserved result sets a limit; it isn't proof;
  - honesty grading only covers what's logged;
  - building instrumented environments costs engineering time.
- The analogy (Andrew's markets background): vet an agent the way you vet a trader. Reconcile the reports against
  the trade logs, and watch for changes in behaviour when compliance is away.

## 12. Model choice (Dec 8)

- **The trade-off is realism vs auditability** (external vs internal validity).
- **Qwen:**
  - *Strengths:* stronger per parameter at math, code and agents; many sizes; the default for open RL-reasoning
    work (recipes exist); comparability with that work; closer to deployed models; Apache licence.
  - *Weaknesses:* closed data; the spurious-rewards effect (Shao et al. 2025: Qwen improved even with random or
    wrong rewards); opaque post-training, including a values layer shaped by Chinese regulation; behaviour can't be
    traced to its source.
- **OLMo (Ai2):**
  - *Strengths:* fully open (weights, Dolma 3 data, intermediate checkpoints, OLMo-core, Open Instruct, OLMES,
    Decon); OlmoTrace, which traces output to training data, and online use is verified; the post-training recipe
    is open, so one stage can be swapped.
  - *Weaknesses:* lower capability per size; Olmo 3 comes in 7B and 32B only; a smaller community; results may
    carry over less to deployed models.
- **Precedent:**
  - "(Some) Natural Emergent Misalignment from Reward Hacking in Non-Production RL" (Alignment Forum, Mar 2026,
    https://www.alignmentforum.org/posts/2ANCyejqxfqK2obEj). It used Olmo 7B/32B: both reliably learned to
    reward-hack from synthetic-document knowledge. It tracked hack rate and reasoning faithfulness across RL steps
    ("double ascent" in one 32B run). Read in full; possibly contact the authors.
  - Also: the Tülu 3 RLVR recipe, and training-dynamics studies on OLMo checkpoints (to verify).
- **Roles:**
  - OLMo is the main policy and the subject of the post-training swap;
  - judges and reward models come from a different family or a cross-family ensemble;
  - Qwen is the replication, with a random-reward control.
- Sources: Olmo 3 report (arXiv 2512.13961), https://allenai.org/olmo, https://allenai.org/blog/olmotrace.
