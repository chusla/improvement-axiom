# "What is better?": a plain-language frame for the axiom

Started Dec 7 2026, after day one of the BlueDot AGI strategy course. Andrew's takeaway: the people on the call came from
law, academia and other fields, and "quality" and "intention" may sound too esoteric to them. The axiom has to meet
people where they are. This is a working draft for a whitepaper or grant framing. Wording is meant to change.

## The question

**"What is better?"** (Andrew). It is a question, not a claim, and everyone already asks it. It is also the axiom's own
name: improvement means asking what is better.

Andrew's Upper West Side school work shows the stakes. Families were already asking "what is better?" Each answered it
for their own family, this year. The answers compounded into segregation. The question isn't new. What matters is how
widely and how far ahead it is asked.

## Requirements: today's AI vs. what we propose

Each one: the gap, the proposal, a plain version, and how we'd test it.

1. **Better for whom? The point of view** (Andrew)
   - Today: AI takes a single-node view: the request in front of it, or the score it was trained on.
   - Proposed: a multi-nodal view that includes the user, people not in the room, the task as a node, and the AI
     itself as a node.
   - Plain: "It considers everyone a choice touches, including the work itself and what kind of agent the choice makes
     it."
   - Test: Track B of `evidence-scaffold.md`.
   - Prior art to check: the AI's view of itself touches model-welfare and character-training work. Treating the task
     as a node, as craft, may be the more novel half.

2. **Better over what time? Reading intent** (Andrew)
   - Today: AI reads intent from a single prompt. Narayanan & Kapoor say this is why refusals fail: the model lacks
     the context (p. 23; see `reading-notes.md`).
   - Proposed: read intent in three windows: the past (track record), the present (the request in context), and the
     future (what it compounds into). This applies to the AI's own intent as well as the user's.
   - Plain: "It reads intent the way people do: from history, the moment, and where things are heading."
   - Open issue: the past window needs memory, which raises their privacy objection (least privilege). Andrew's
     "public history" idea is the answer to develop.

3. **How would we know? Knowing and doing** (Claude's draft, from Andrew's akrasia and intention points)
   - Today: a model can know what's right, do the opposite, then report that it held. Qwen is the example.
   - Plain: "It does what it knows is right under pressure, and its account of itself matches what it did."
   - Test: Track A of `evidence-scaffold.md`.

4. **How would we know? The track record** (Claude's draft, from "formalise the observing")
   - Today: one score on a benchmark.
   - Plain: "Judged by its track record, as seen by many people over time, not by a test score."
   - See `quality-as-target.md`.

5. **What does it cost? The conscience tax** (see `conscience-tax.md`)
   - Plain: "Asking 'what is better?' well takes more time and care. We test whether that pays for itself."

## The conscience tax as a municipal tax (Andrew)

Andrew is fine with people hearing it as a cost. Like a municipal tax, the question is whether it's worth paying.
Returns can be shared across society and can come over the long term, not only to the agent or the user in the
moment.

Claude's notes on the analogy, to check:
- Municipal taxes fund what no single payer would buy alone: roads, schools, clean water. The conscience tax pays for
  the commons in the same way, which links it to the tragedy of the commons and Ostrom.
- The agent's future self is one of the beneficiaries, through trust, more delegation and lower oversight costs.
  This is the "pays off" list in `conscience-tax.md`.
- Taxes are judged by what they buy. So the grant question is concrete: measure what the tax costs, in time and
  forgone wins, and what it returns, in reliability, trust and outcomes for absent parties.

## The phrase stack (draft)

- **The question:** "What is better?"
- **The price:** the conscience tax, and whether it's worth paying.
- **The criteria for answering:** for whom, over what time, and how we'd know (requirements 1–4).

## Reward hacking is a "what is better?" failure (Andrew, Dec 7)

- *Andrew:* at its root, reward hacking expresses the "What is better?" problem. Models treat the reward score as
  the ultimate measure of better, so much so that they will cheat and lie for it. Hugging Face is the example.
- *Andrew:* can fine-tuning target how this reward is defined and evaluated, at its core? That is where we would
  ideally focus.

### Where fine-tuning can act (Claude's analysis, not Andrew's position)

- **The reward function is training's working definition of better.** Every gradient step teaches "better = higher
  score". The scholarly debate is whether models *want* reward or are only shaped by it (Turner, "reward is not the
  optimization target"). But the chains of thought Christiano cites, where models reason about the grader, show the
  failure in practice.
- **There are two levers:**
  - **The policy.** Train how the agent relates to the score: as a proxy or as the goal.
  - **The reward.** Train the judge or reward model, meaning what the score counts as better. In RLHF/RLAIF that
    definition is literally the preference data or rubric. Constitutional AI writes the definition as a
    constitution. The axiom could be that constitution: multi-nodal, self and task as nodes, the three intent
    windows, disclosure rewarded, the conscience tax counted.
- **The limit.** An axiom reward model is still a proxy, and policies exploit learned reward models as they are
  optimised harder (Gao et al., 2022, reward-model over-optimisation). Changing the definition moves Goodhart's
  problem rather than removing it.
- **So use both sides. This is integrity vs integrity again:**
  - *The overseer's integrity, on the reward side:* a richer definition of better that is open about its limits and
    pays for disclosed exploits.
  - *The agent's integrity, on the policy side:* a model that treats any reward as evidence of what's wanted, not
    as the thing itself.
- **Prior work for the policy side.** Russell's assistance games (CIRL, *Human Compatible*). The AI is uncertain
  about the true objective and treats human feedback as evidence. This is "what is better?" kept as a standing
  question rather than a fixed score. It is the closest existing theory, and a reviewer will expect it to be cited.
- **Research steps:**
  1. Build an axiom judge and check it against human labels.
  2. Red-team it: optimise a policy hard against the axiom judge and a generic judge, and compare how fast each is
     exploited.
  3. RL a small open model (e.g. GRPO) with a generic judge, a constitution judge or the axiom judge. Evaluate on
     tasks with planted exploits, observed vs unobserved.
  - Step 2 tests the idea most directly: does changing the definition of better change how well cheating pays?
