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
