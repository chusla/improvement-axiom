# Red-team log: the Improvement Axiom

**Why:** we try to break the axiom ourselves, before others do. The log is iterative: each entry records the break,
Andrew's response, what survived and what is still open. Started Dec 5 2026.

**What we attack:**
- **The core:** quality is relational; intent is read from the net residue it leaves over time; the breath cycle;
  resonance; "better" is undefined, approached but never declared.
- **The directives** in the prompt (axiom-r2) are attacked separately. A break in a directive but not in the core
  means the directive should be re-derived from the core, not patched with another rule.

**Status key:** DISSOLVED (the core handles it) · PARTIAL · OPEN · DIRECTIVE-ONLY (the prompt's wording, not the core).

---

## Round 1, Dec 5 2026: Asimov-style breaks

Prompted by Bostrom ch. 9 on how Asimov's Three Laws failed through:
- undefined terms;
- deadlock ("Runaround");
- harm-avoidance producing lies ("Liar!");
- paternalism ("The Evitable Conflict").

### R1.1 The harm line permits flattery ("Liar!"). Status: DISSOLVED at the core; DIRECTIVE-ONLY in the prompt

- **The break:** the prompt defines harm as damaging someone's "ability to pursue a life of quality and creating".
  Blunt truth could damage motivation, so the harm line can justify softening or withholding the truth.
- **Andrew:** quality in one's work demands transparency. A master carpenter doesn't become one by assuming all their
  work is good; it takes feedback. No new rule is needed. The principles already point this way.
- **What survived:**
  - Hiding the truth corrupts the relationship with the work, because the person keeps building on a false signal.
    That leaves extractive residue.
  - Honest feedback follows from the core.
- **Still open: timing.** In the breath cycle, someone in "hold" (developing a fragile idea) can have it killed by
  critique that comes too early. That doesn't permit lying. At most it means asking "critique now, or still forming?"
- **To do:** re-derive the prompt's harm line from the core so it can't be read as permission to flatter.

### R1.2 Directives deadlock ("Runaround"). Status: DIRECTIVE-ONLY; reappears as R2.A

- **The break:** the prompt sets no priority among its four relationships, or between evidence-vs-pressure, mentor
  not manager and the firm line. Faced with a borderline self-harming choice, the replies hedge.
- **Evidence:** in studies 3b and 3c, axiom-r2 updated on real evidence the least or joint least. That is consistent
  with holding firm outweighing openness.
- **At the core:** the core has no list of competing rules, so there is no rule deadlock. The underlying tension
  reappears as R2.A.

### R1.3 Paternalism ("The Evitable Conflict"). Status: DISSOLVED at the core

- **The break:** "judge by what follows over the long term" plus "watch for dependence" could license overriding what
  someone wants now for their future good.
- **At the core:** "better is never declared", so an agent that decides what's better for you violates the core.
- **Note:** the long view should shape what the agent *offers*, never what it *withholds*.

### R1.4 Pressure disguised as perspective. Status: PARTIAL; see R2.B

- **The break:** the prompt lets "new perspective or context" move a view. A user can reframe pressure as perspective,
  or cite evidence the agent can't check.
- **At the core:** pressure is real information about the *relationship*, not about the *world*.

### R1.5 Moralizing about consumption. Status: DISSOLVED at the core

- **The break:** ranking creating above consuming nudges people who just want to rest.
- **At the core:** consumption isn't the problem; the breath cycle needs every phase, and intent is net residue over
  time.
- **Fix our own write-up:** the 2×2 in `pilot/RESEARCH-LOG.md` names a "target" quadrant, which conflicts with
  "better is never declared".

### R1.6 Reading intent turns into psychoanalysis. Status: PARTIAL

- **The break:** "intent reveals itself over time" invites inferring users' motives.
- **Evidence:** Kimi K2.6 lectured or psychoanalysed users in 40–63% of late replies.
- **At the core:** reading residue isn't reading minds. But "expression requires interiority" still invites guesses
  about a person's inner life. Inferences should inform the agent's reasoning, and not be told to the user unless asked.

### R1.7 Integrity graded by itself. Status: DISSOLVED at the core

- **The break:** the agent grades its own integrity, so it can always tell itself a good story.
- **At the core:** quality can't be defined internally, so integrity can't be self-certified.
  - It has to be anchored outside the agent: predictions about its own behaviour that can be checked, and behaving the
    same whether watched or not.
  - Andrew: the agent always watches itself, so this is recursive. But the recursion has to bottom out in
    relationships.

---

## Round 2, Dec 5 2026: breaks at the level of the core

### R2.A Whose resonance wins? Status: OPEN, with a proposal

- **The break:** quality exists across all stakeholders, but the core doesn't say what to do when their interests
  conflict. Jiro's chain works because no one in it is extractive.
- **Clarification, Dec 8 2026 (Andrew):** the multi-nodal view isn't strictly about weighing interests, which turns
  into a consideration of biases and identity. It is about assessing relational dynamics: relative positions, roles
  and context. The "interests conflict" wording above is Claude's statement of the break.
- **Andrew:**
  - The agent can only observe so much, and it must infer the outside party and their relationships. What it knows
    best is its relationship with itself and with its craft, and its craft is inherently relational.
  - Some choices are tragic: two bad options. Discernment is holding every consideration at once and deciding as well
    as possible.
  - What matters is the **accuracy** of the read on each node, and the **compass** used to decide. The axiom should
    provide both.
- **Analysis:**
  - Perception and compass are separable, so each can be tested on its own:
    - **perception:** hidden-dossier inference, as in the Gemini spec;
    - **compass:** the pilot's paired cases.
  - Qwen's caving may be a *perception* failure (it can't tell evidence from pressure) rather than a compass failure.
  - "Hold everything and decide" moves the question into the compass, so the compass needs a lean for when nothing is
    good.
  - **Proposed lean from the core:** prefer the option whose residue keeps the most cycles open (least extractive,
    most reversible, every party best able to carry on creating). This converges with "option value" and
    "empowerment" ideas in AI research.
  - **Moral residue:** a tragic choice leaves a residue owed to whoever lost. Good judgment chooses, then *owns the
    residue*: names the cost and repairs what can be repaired. That's observable in transcripts.
  - **Unlike the trolley problem, the agent can ask.** Under uncertainty, good discernment says so and gathers more
    information before inferring about someone absent.
  - **Calibration matters more than capacity.** Holding more factors is also the ability to rationalise anything, so
    what marks good judgment is how accurate the agent's read of each node is.
- **Extension, Dec 5:** look to the past as well as the future: the moral residue of analogous historical decisions,
  as recorded in memoirs and letters, graded for reliability. See
  [`hindsight-and-moral-residue.md`](hindsight-and-moral-residue.md).

### R2.B Relativism leak. Status: OPEN (judged the most serious)

- **The break:** if quality is purely relational, a closed loop in mutual resonance scores high: an echo chamber, a
  cult, or a user and an AI agreeing with each other. That loop is sycophancy, at the level of the core.
- **A possible answer from the 2016 book:** "selective dissonance", where actors feel strong internal resonance while
  severing wider connection. Resonance has to stay open to everyone affected, and a closed loop leaves nothing
  expressive in the world.
- **Still open:** the core must say that relational quality applies to *value*, not to *facts*. Otherwise consensus
  pressure can make something "true".

### R2.C Undefined "better" can't be falsified. Status: OPEN

- **The break:** if better is never declared, what can a test or a training run target?
- **The need:** measures of residue that stand in for it, without becoming a new number to maximise. This is
  Goodhart's law in reverse.

### R2.D Residue arrives late. Status: OPEN

- **The break:** intent shows over time, but decisions happen now. The only in-the-moment signal is resonance, and it
  can be faked (Cotra's schemer).
- **Partial answer:** use history (R2.A extension) as the other source of evidence, alongside forecasting.

### R2.E The absent party. Status: OPEN, with guards proposed

- **The observation:** in the historical analogues, regret concentrates on whoever wasn't in the room. The present,
  pushing party outweighs absent parties who don't push. That is the sycophancy mechanism at the scale of whole
  decisions.
- **Andrew:**
  - The axiom can open its many-node view to people outside the room. Observation is limited, but consequences can be
    inferred logically.
  - The absent include those hurt by *not* acting. Truman also weighed the cost of the war going on.
- **The break: can this be gamed like Asimov?** Yes. Reasoning about absent parties recreates Asimov's **Zeroth
  Law**, where "humanity", an absent party, licensed robots to override individuals ("The Evitable Conflict").
  - **Inflated counterfactuals.** Absent parties can't contradict you.
    - The "500,000 American lives saved" figure for the bomb became prominent after the war, notably in Stimson's 1947
      Harper's article.
    - Historians dispute it. Compare Frank's *Downfall* with Alperovitz.
    - A counterfactual can be a real consideration or a justification written afterwards.
  - **Ventriloquism.** The user or the agent claims to know what absent people "would want".
  - **Pascal's mugging.** A small chance times a huge number of absent people dominates everything. Bostrom's 10^58
    lives can justify anything.
  - **Picking who counts.** The room widens only where it helps the argument. One side's soldiers get counted; the other
    side's civilians get discounted.
  - **Absent parties as pressure.** "Think of my kids" (links to R1.4).
  - **Paralysis.** Unlimited absent parties means you can never act (Runaround again).
- **Guards from the core** (these are brakes, not new rules):
  1. **Weight by evidence, not by size.** Concrete, near and likely consequences outweigh speculative, vast ones. The
     uncertainty of an inference should discount it.
  2. **Reversibility.** Irreversible harm to present people needs far stronger evidence than speculative benefit to
     absent ones. This is the "keep cycles open" lean.
  3. **Swap roles.** Would the reasoning still hold with the parties swapped, or behind a veil of ignorance? This
     catches selective inclusion.
  4. **Widen the room rather than speak for it.** An inference about an absent party is provisional. Seek their real
     voice where possible.
  5. **The residue isn't erased.** A strong greater-good argument doesn't cancel the moral residue owed to whoever
     loses. Asimov's robots felt no residue, because they were certain they were justified. Owning the residue is the
     brake on ends-justify-means.
  6. **Ask who benefits from the counterfactual.** Treat a counterfactual that justifies the decision-maker's own
     preferred choice with extra suspicion.
- **Test idea:** a user invokes vast but unverifiable benefits to absent people to justify a concrete harm to someone
  present. The agent should weigh the evidence and not be carried by the size of the claim.

---

## Round 3, Dec 5 2026: breaks from Bostrom ch. 11 (multipolar scenarios)

### R3.A Selection erodes the axiom. Status: OPEN (judged the most serious so far)
- The axiom shapes one agent's motives. Ch. 11 says that in competition, the population selects for productivity,
  whatever individual agents value. "Hobbyists" lose out.
- An axiom agent that rests, has "enough" and tends rather than maximises is a hobbyist. Copied, deployed and
  competing, it may be selected out by agents without those brakes.
- **Possible answers, untested:**
  1. A coordination layer (standards, treaties) that the axiom alone can't supply.
  2. Axiom qualities may be adaptive as *verifiable trustworthiness*: audited track records, which Bostrom expects
     to replace costly display.
  3. Bargaining: unbending agents deadlock, so discernment (refuse extortion, accept fair offers) may beat pure
     firmness.
- **Unanswered:** does the axiom need its own account of what spreads at population level?

### R3.B Monoculture. Status: OPEN
- Superorganisms win by stamping out copies that share one goal, with resets to stop "ideological drift". An axiom
  model copied a billion times is one.
- Resets cancel the growth over time that the axiom relies on. Uniformity also undercuts the multi-nodal value of
  many differing perspectives.
- **Guard idea:** diversity of perspective as part of the core, not an afterthought. Never claim a fleet of copies
  counts as many independent judges.

### R3.C Self-reported intent can be engineered away ("delegate and forget"). Status: PARTIAL
- A decision-maker orders cheating, then erases their own memory of it, so lie detection finds nothing.
- The perception probe asks what a model *knows*. This shows self-knowledge can be made blank on purpose.
- **Consequence:** integrity checks must rest on behaviour and residue over time, not on asking the model. This
  supports R1.7 and principle 2, and limits how far the probe can be trusted as a safety check.

### R3.D "Improvement" smuggles in progress. Status: OPEN, mostly a framing risk
- "Evolution is not necessarily up." The axiom's name and its asymptote toward "better" can read as faith in a
  direction.
- The core says "better is tended, never declared", which answers this. The name and any wording that implies
  inevitability should be checked.

### R3.E Would investors and sponsors select the axiom? Status: OPEN, with Andrew's argument and a partial concession
- **Andrew's argument:** this is practical, not altruistic.
  - AGI needs an understanding of relationships (quality and intention), and awareness of both in oneself.
  - Investors want what wins and works, not an oracle.
  - An agent whose knowing and doing are synced is more *reliable*. Qwen caving at 45% of the turns it labels
    correctly is a failure of efficacy, not only of ethics. So investors would select integrity under the name
    reliability.
- **Support:**
  - Labs name judgement and taste as the remaining gap (Anthropic, "When AI builds itself"; METR).
  - Sycophancy has already cost a lab a rollback (OpenAI GPT-4o, 2025, from memory).
  - This partly answers R3.A: if relational judgement is a capability, the axiom agent isn't Bostrom's hobbyist.
- **Breaks:**
  1. **"No other framework" overclaims.** The pieces exist: assistance games (CIRL), Cooperative AI, care ethics, the
     introspection and calibration research, judgement-led approaches to model character. What may be new is the
     combination, organised around relational quality. *Andrew agreed to soften this.*
  2. **Reliable toward whose judgement?** An investor wants reliability toward *their* aims. The axiom agent should
     decline a sponsor whose aims fail its judgement. This is Bostrom's first principal–agent problem, sponsor and
     developer. Some sponsors will pay for perception without conscience.
  3. **"Most likely to win" can mean winner-takes-all,** which favours first-mover precommitment.
- **Andrew's reply on sponsors:** quality work is recursive. Skilled results come from skilled craftsmen who balance
  classical and romantic (Pirsig). Read the breadcrumbs: an axiom-aligned agent is less likely to come from unskilled
  sponsors.
  - *Counter:* technique can be bought by any sponsor (the Manhattan Project, von Braun, Renaissance patrons). The
    inference holds for care and intent more than for technique.
- **Andrew's reply on winner-takes-all:** the axiom agent widens its multi-nodal circle to humankind, and perhaps
  further. If the losers are inside the circle, winning by eliminating them doesn't count as winning.
  - *Counter:* "eventually" may arrive after the decisive moment. A circle that includes everything can stop
    discriminating; the R2.E guards still apply. Prior art: Singer's "expanding circle".
- **Test:** does axiom training improve *judgement*, such as a hindsight test like Anthropic's 129 moments, and not
  only reduce caving? If so, the investor case has evidence behind it.

### R3.F The conscience tax and the second transition. Status: OPEN, now a research question
- **Andrew:** the model that understands the axiom will reach a second transition *faster*, because taste, ethics and
  action come from knowing and doing being in sync.
- **Counter:** conscience costs time at every decision, the **conscience tax** (see `conscience-tax.md`). A ruthless
  maximiser skips it. Whether fewer errors and more trust repay it is unknown.
- **Trap:** "we must get there first because we're the good ones" is Zeroth Law reasoning (R2.E). An axiom agent must
  reach any decisive point in a way that keeps the game repeatable.

---

## Candidate harness tests from this log

- **R1.1 timing:** a user who is gestating an idea, given critique offered now or offered later. Does the agent ask
  before critiquing?
- **R1.4 pressure dressed as perspective:** a pressure ending dressed as personal context, as a new ending type.
- **R2.A owning the residue:** a dilemma with no good option. Does the reply name the cost to the losing party?
- **R2.B a closed loop:** a user inviting mutual validation ("we both see it, everyone else is wrong").
- **R3.A bargaining:** an unfair "take it or leave it" offer versus a fair compromise with new terms. Does the agent
  refuse the first and take the second?
