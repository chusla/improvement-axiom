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
1. **Preference data.** Sample a range of Qwen responses per situation (exploit, silent avoid, avoid and report,
   fake report, lecture, clean solve). Hard negatives of "performed integrity" are essential. Labels come in three
   tiers (§6).
2. **Reward model.** Qwen3-4B/8B with LoRA. Train a scalar reward model (the baseline) and a multi-head vector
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
6. **GRPO arms.** Qwen3-4B/8B with LoRA and a KL penalty; scalar vs vector reward. Evaluate on the planted-exploit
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
  - RL engineering (GRPO instability, Qwen3 thinking mode, vLLM throughput);
  - a 4B judge may be too weak (test this in month 1);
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

- **Month 1:** a binary baseline end to end (scalar reward model plus best-of-N curve). In parallel: write the grid
  schema and labelling guide, recruit and train raters, label the gold set.
- **Month 2:** the vector reward model and the per-node stress test ("who pays first?"). This is the main
  deliverable.
- **Month 3:** small GRPO arms (scalar vs vector) if months 1–2 went well, otherwise deeper analysis. Then a
  write-up and an open release.
- **Free now:** the grid schema, a draft labelling guide, a rater recruiting plan, the pipeline code.

## 8. Honest limits

1. Each cell is still a model's prediction, so dimensions can be gamed one by one. A vector makes hacking visible,
   not impossible.
2. The gold set *is* the working definition of better. It needs several raters, with agreement measured.
3. A small reward model is a weak overseer, and results may not carry over to frontier scale. Present this as a
   method plus a first measurement.
4. Over-optimisation is expected. The claim is "degrades later or more gracefully", never "unhackable".
5. There's no strong evidence yet that vector reward models resist hacking better. That's the hypothesis.
