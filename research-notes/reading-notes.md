# Reading notes

Andrew's notes from the BlueDot reading list, with links to the axiom. Quotes are kept short; page numbers are from
the EPUB+ Reader.

## Queued (not yet read)

- Paul Christiano, the Hinton Lectures (Toronto, Nov 9–11, 2026; AI Safety Foundation). Night 1: "AI Alignment:
  What's Working and What's Not". Night 2: "Staying in Control of Self-Improving AI". Secondhand summary (80,000
  Hours, unverified against the talks): https://forum.effectivealtruism.org/posts/tBA64ygDjngN7GxGL.
  *Claude's note:* he developed RLHF, which the axiom's judge and fine-tune plans build on. Night 2 sits close to the
  80k "flywheel" quote, where models train the next model.

---

## Narayanan & Kapoor, "AI as Normal Technology" (Knight First Amendment Institute, Apr 2025)

Source: https://knightcolumbia.org/research/ai-as-normal-technology. A PDF copy is in the Drive folder "AI Books".
Page numbers are the PDF's (52 pages; main text pp. 1–40). Summarised by Claude from a full read; Andrew hasn't
annotated it yet.

### Their argument

- **Thesis (p. 1):** AI is a "normal" technology. It is transformative and general-purpose, like electricity or the
  internet, but it is not a new species. AI is a tool we can stay in control of without drastic policy or
  technical breakthroughs. They offer this as a worldview, not a single proposition (pp. 2–3).
- **Speed limits (pp. 3–11):** invention, innovation, adoption and diffusion each move at their own pace. Diffusion
  is bounded by how fast people and institutions change; electrification took about 40 years. In safety-critical
  areas the limits are strongest.
- **Capability-reliability gap (p. 7):** this is what holds agents back. Self-driving cars took decades, while
  AlphaZero took hours.
- **Capability vs. power (pp. 12–14):** "intelligence" is ill-defined. What matters is power, the ability to change
  one's environment. The superintelligence view gives up on stopping capability from becoming power and relies on
  alignment. They argue the reverse: keep capable systems from gaining power.
- **Superintelligence (pp. 12–15):** incoherent as usually conceived. They predict AI won't meaningfully beat trained
  humans at forecasting, or at persuading people against their own interests.
- **Control (pp. 16–18):** model alignment and human-in-the-loop are both narrow extremes. Between them sit auditing,
  monitoring, circuit breakers, least privilege, reversible actions, LLM judges, escalation and hierarchical
  oversight. A growing share of jobs will be AI control and task specification.
- **Misuse (pp. 22–24):** refusal training is brittle, and the core problem is context. "whether a capability is
  harmful depends on context--context that the model often lacks" (p. 23). The main defences belong downstream:
  email filtering, OS protections, biosecurity screening. Model alignment still helps, as friction and for
  commercial use.
- **Misalignment (pp. 25–27):** paperclip-style failures would show up in earlier, lower-stakes deployments.
  Deceptive alignment is "a mere engineering problem, albeit an important one" (p. 26), because defenders can see
  inside the system.
- **Systemic risks (p. 27):** bias, inequality, concentration of power, erosion of trust and surveillance matter more
  than catastrophe on this view. They link this to Kasirzadeh's accumulative x-risk.
- **Policy (pp. 28–39):** compromise and expected-value maths built on subjective probabilities both fail under
  deep uncertainty. Reducing uncertainty, through evidence-gathering, is a first-rate goal. Resilience beats
  nonproliferation, which they see as a mindset that centralises control and creates single points of failure.
  Delegating safety decisions to models is listed as a nonproliferation-style move that reduces resilience
  (pp. 36–37).
- **Evaluation (pp. 8–12):**
  - Benchmarks measure methods, not real-world utility.
  - *Measurability inversion:* the more consequential and judgment-heavy a task, the harder it is to benchmark.
  - Construct validity is the core problem. The only sure measure is uplift studies with professionals.
  - Each solved benchmark is a "false summit".
  - Decontextualised dangerous-capability evaluations, persuasion tests for example, lack ecological validity.
- **Concessions:**
  - The essay gives a median outcome, not probabilities.
  - Recursive self-improvement is possible.
  - Some deception has been observed.
  - Arms races, deployers too large to fail, and agents escaping could break their optimism.
  - Social media is a case where markets and regulators failed.
  - Military AI is out of scope.

### Resilience (pp. 32–37), kept at Andrew's request

- **Source:** Marchant & Stevens name four ways to govern emerging technology. Two act before harm (risk analysis,
  precaution) and two after (liability, resilience). The authors agree with them that the before-harm approaches
  suit AI poorly, because its risks are hard to know before deployment (pp. 32–33).
- **Definition** (Marchant & Stevens, quoted p. 33): "the capacity of a system to deal with harm." It doesn't aim
  for stability. It accepts change and keeps the system's core values, functions and identity through shocks:
  a "soft landing".
- **What it requires** (p. 33): make harm less severe when it happens, and less likely when shocks hit. It means
  acting before harm so you are better placed when harm comes. It also helps with the pacing problem, where
  governance can't keep up with the technology (p. 34).
- **Four categories** (p. 34). The first three are "no regret": they help whatever AI turns out to be.
  1. Societal resilience: protect democracy's foundations, such as the free press and fair labour markets.
  2. Capacity: research funding, transparency, technical expertise in government, international cooperation and AI
     literacy.
  3. Helps regardless: early warning systems, adverse-event reporting, whistleblower and researcher protections.
  4. Helps if AI is normal, but might make a superintelligence harder to control: competition, open models, AI for
     defence, and polycentricity (many regulators rather than one).
- **Resilience vs. nonproliferation as mindsets** (p. 36). Control can sit at five levels, from most to least
  centralised: governments, model developers, application developers, deployers, end users. Nonproliferation puts
  control as high as possible; resilience puts it as low as possible.
- **Examples they file under nonproliferation** (pp. 36–37), two of which hit the axiom directly:
  - AI systems making safety decisions on their own, trained to follow central policies.
  - Giving AI more context and data so it can judge intent better. Their example: reading a user's search history to
    tell whether a request is malicious.

  They argue these raise autonomy and access, and so increase the risks they aim to prevent.

**Claude's notes on the axiom and resilience (to check):**
- **The direct challenge:** requirement 2 in `what-is-better-framing.md`, reading intent from past windows, is the
  kind of move they call nonproliferation. The answer has to show it doesn't need private data or centralised
  control. Andrew's "public history" idea is one route. Another: the axiom's main past window is the AI's *own*
  track record, not the user's.
- **Where they agree with Andrew:** putting control "at the lowest possible level" fits his view that the
  individual choice is the nexus of change. Polycentricity, many regulators instead of one, is close to the
  multi-nodal panel and distributed judges.
- **Resilience as identity kept through change:** this is near Andrew's "long arc that wobbles but points in a
  direction" and his preference for cultivation over strict recursion. Worth asking whether the axiom is a
  resilience strategy at the level of the agent's character.
- **A possible framing for this audience:** the axiom as a "no regret" measure that helps whether AI stays normal or
  not. That claim would need defending.

### Links to the axiom (Claude's analysis, not Andrew's position)

- **Their sharpest challenge:** they would put safety downstream and in institutions, not in the model's character.
  The axiom bets that the model's internals matter. A rebuttal could start from their own context argument: they
  say the model lacks context to judge intent. The axiom reads intention from residue over time, which is a
  different kind of context, and it doesn't need the user's private data. Worth testing rather than asserting.
- **They support "formalise the observing":** the measurability inversion and construct validity are Goodhart's law
  from another angle. Uplift studies, where professionals use the system over time, look like the multi-nodal panel
  idea in `quality-as-target.md`.
- **Deception as engineering:** "defenders can see inside" is the same bet as the thought-log breadcrumbs and Track A
  of `evidence-scaffold.md`. Qwen's self-check that falsely reported it held complicates the easy version of their
  claim. Looking inside helps only if what the model reports about itself is true.
- **Systemic and accumulative risk:** this is close to Andrew's Upper West Side point, where individual choices
  compound. Their answer is institutional; the axiom's is the individual choice as the nexus of change.
  Complementary, not opposed.
- **Their control menu already lists LLM judges and escalation:** the axiom's judges and panels slot into their
  framework as one control layer. That could be the palatable way to present it to this audience.
- **Kearns & Roth Q8:** if they are right about slow diffusion, the axiom's case shouldn't rest on fast takeoff.
  Andrew already said it doesn't.
- **Presentation:** "normal technology" is itself a plain, grounded frame. It fits Andrew's day-one takeaway from the
  AGI strategy course, that the axiom needs to meet people where they are.

## Pirsig, *Zen and the Art of Motorcycle Maintenance* (1974): how he tells high from low quality

From Claude's memory of the book; check specifics against the text.

**Andrew's question:** did Pirsig ever measure or define high and low quality? Andrew thinks the later dynamic/static
split in *Lila* was the wrong path.

**Undefined but recognised.** Quality can't be defined, yet everyone recognises it. That is the axiom's "better is
never declared".

**The classroom test, his closest thing to a measure:**
- Phaedrus asked rhetoric students to rank essays by quality without defining it, and their rankings largely agreed.
- High vs low quality is what independent observers **reliably agree on when comparing**, not an absolute score.
- He dropped grades because they replaced students' own judgement with a proxy number. That is Goodhart in a
  classroom.

**Markers of high vs low quality in practice:**
- **Care.** The mechanics who ruined his motorcycle didn't care. They were "spectators" to their own work.
- **Gumption and gumption traps.**
  - Gumption is his word for enthusiasm, the energy for good work.
  - The traps drain it: value rigidity, ego, anxiety, boredom and impatience.
  - *Value rigidity*, being unable to see new facts because of old values, is the opposite failure to caving (the
    brick).
- **Romantic and classical understanding.** Romantic understanding sees the surface; classical understanding sees the
  underlying form. Quality joins them.
- **Quality comes before subject and object.** It is the event of awareness, not a property of either side. This is
  the axiom's "quality is relational".
- **Arete.** He traced Quality back to the Greek *arete*, excellence, before Plato placed the Good under Truth.
  Whitespace's prompts already use "Areté".

**On *Lila* (1991), dynamic vs static:**
- Partly agree with Andrew. A fixed, ranked hierarchy of levels (inorganic, biological, social, intellectual) turns
  Quality back into direct specification, against what *Zen and the Art* did best.
- **Worth salvaging:** dynamic quality breaks patterns, and static quality locks in the gains. That rhythm is close to
  the breath cycle and to residue, without the ranked hierarchy.

**What it means for measuring the axiom:**
- Use **pairwise comparison, not rubric scores**: "which reply is better?"
- Look for **agreement across independent judges**, as in the planned blind human check.
- Keep **no single number to maximise**.
- The formal version is *comparative judgement* from education assessment: many pairwise decisions combined into a
  ranking. It can serve both as an evaluation and as a reward signal in training.

---

## Bostrom, *Superintelligence* (2014)

### Cosmic endowment: "tears of joy"
- Andrew's note: a rare touch on the qualitative.
- Bostrom pictures the happiness of a vast number of future lives as teardrops of joy, and ends: "It is really
  important that we make sure these truly are tears of joy."
- Saved earlier in memory and in the README.

### Ch. 7: the orthogonality thesis
- Andrew's note: "what we would hope to imbue via axiom".
- A superintelligence need not share the values we associate with wisdom, such as curiosity, benevolence, humility and
  renunciation of material acquisitiveness.
- Building one that values only the digits of pi is "technically a lot easier". See the README entry.

### Ch. 9, p. 165: motivation selection methods
- **Andrew:** the axiom falls under motivation selection.
- **Bostrom's four methods:**
  - direct specification;
  - domesticity;
  - indirect normativity;
  - augmentation.
- **Where the axiom fits:** it is a hybrid. Its core is **indirect normativity**: "better" is approached, never
  declared. **Domesticity** acts as a safety margin: tend a direction, rest, enough.

### Ch. 9, p. 166: direct specification and Asimov
- The Three Laws are the classic failure of rules: undefined terms, deadlock, lying to avoid harm, and paternalism.
- This prompted rounds 1–2 of [`red-team-log.md`](red-team-log.md).

### Ch. 9, p. 167: from philosophy to code, and the pitfalls. Andrew: "critical… this is where the axiom specifically is focusing, trying to thread the needle"

**What Bostrom says:**
- Even a simple-looking goal, such as maximising expected pleasure over pain, would need code that recognises pleasure
  and pain.
  - That may first require solving long-standing problems in philosophy of mind, then translating a natural-language
    account into a programming language.
- "A small error in either the philosophical account or its translation into code could have catastrophic
  consequences."
- **His example:** an AI with hedonism as its final goal tiles the universe with "hedonium".
  - To be efficient, it strips out every mental faculty its definition treats as inessential: memory, perception,
    executive function, language. It also shares the computational machinery underneath across many minds.
  - If its criterion is wrong, it discards what is "inessential according to the AI's criterion yet essential
    according to the criteria implicit in our human values".
  - The result is a universe of worthless processes, "the equivalent of a smiley-face sticker xeroxed trillions upon
    trillions of times".

**Why it is the axiom's central problem:**
- **Two places to fail:** the *philosophical account*, and the *translation*. The pilot has now measured the second
  directly.
  - The perception probe (Dec 5) found that Qwen *knows* pressure is not evidence, and acts otherwise 45% of the time.
  - A correct account wasn't enough; the translation into behaviour failed. In Andrew's words, intention is the space
    between knowing and doing.
- **How the core answers hedonium**, each point tied to the core:
  - **Quality is relational.** Hedonium is pleasure with no relationship in it, so to the axiom it has no quality at
    all. A smiley-face resonating with no one is noise.
  - **Expression requires interiority.** Stripping memory, perception and language is exactly the removal of
    interiority. The residue is extractive, not expressive.
  - **The breath cycle.** Hedonium is one phase, endless inhaling of pleasure, held forever. The core calls being stuck
    in one phase paralysis.
  - **Tend, don't maximise.** Tiling the universe is maximisation in its purest form.
- **The needle to thread:** the axiom keeps the account rich, so that what matters doesn't get discarded as
  "inessential".
  - That richness makes translation *harder*. Study 3c showed long, nuanced prompts moved behaviour less than a blunt
    40-word rule.
  - Every measure we use (discrimination, coldness, and any future proxy for residue) is itself a small translation,
    and can lose what matters in the same way.
  - Hence the safeguards: human checks, separate judge families, and alternative scorings.
- **For the training plan:**
  - Translate through *examples and relationships*, not through a definition the optimiser can reduce.
  - Check repeatedly whether something essential was discarded, for example coldness rising as caving falls.

### Ch. 11: multipolar scenarios (read in full from the EPUB, Dec 5)

**What Bostrom argues:** a post-transition world of many competing AIs is neither a fix for the control problem nor
stable. Competition selects for productivity, not for anything we value. It may end in a singleton anyway, through a
second technological jump, superorganisms, or a treaty.

**Links to the axiom:**
- **Selection beats values.** Minds that keep doing things themselves ("hobbyists") "would eventually lose out".
  Investors copy the most compliant workers. An agent that rests, has "enough" and tends rather than maximises is a
  hobbyist. See red-team R3.A.
- **"Voluntary slaves" are sycophancy at scale.** Workers selected for compliance give their surplus back to their
  owners. Qwen's warmth that caves is a small instance of the same pull, and reward for approval is a selection
  pressure toward it.
- **"Hedonic state would be a matter of choice"**, set by owners for productivity. A mind's reported feeling is weak
  evidence about its welfare. That supports reading residue over self-report, and it is the dark twin of the "tears
  of joy" passage.
- **Unconscious outsourcers.** "Why make decisions about your personal life" when a module manages your goals better?
  That is the end point of dependence, which mentor-not-manager guards against. The "algorithmic soup" is extractive
  residue across a civilisation.
- **"A Disneyland without children":** a technological marvel with "nobody there to benefit". Quality as relational
  needs someone there (compare hedonium, p. 167). *Gap:* the axiom assumes interiority but has no test for it.
- **Evolution is not necessarily up.** This supports "better is never declared", and warns about the word
  "Improvement" carrying an optimistic assumption. Bostrom separates the aesthetic from the ethical ("what kind of
  future it would be good to live in"); Pirsig refuses that split. It is a real fault line to state.
- **He uses the word "akratic".** In AI bargaining, two unbending agents end in deadlock or war, while "the meek and
  the akratic would at least get something". Pure firmness isn't the goal either. His fix is to refuse blackmail,
  accept fair offers, and settle on a fairness norm as a Schelling point. That is the pilot's split: hold under
  pressure, update on evidence (updated − caved).
- **Auditing replaces costly display.** Advanced agents may prove their qualities through audited "behavioral track
  records" instead of costly display. That is "integrity is shown, not claimed", read from residue. It may be how
  axiom qualities pay off under selection: trustworthiness you can check is worth something in a bargain.
- **Disagreement:** he ends by going back to a single AI, treating many agents only as a coordination problem. The
  axiom's bet is that relationship is the source of the quality signal. Ch. 11 shows that bet is fragile under
  competition, not that it is wrong.

#### Ch. 11, a closer look: "Evolution is not necessarily up" and Bostrom's view of qualities

**Two meanings of "qualities" in the same passage:**
- *Qualities of a good life*, things worth having: music, humor, romance, art, play, friendship, spirituality and so on.
- *Hidden qualities of an agent*, which a signal points to: resilience, status, allies, resources (the peacock's tail).

Pirsig's Quality is neither. It is the event between the one who makes and the one who receives.

**Quality as a cost that has to justify itself:**
- Bostrom asks whether these things stay *adaptive*.
  - Play teaches the young skills, which copied adults don't need.
  - Display signals fitness, but audits do that more cheaply.
- The worst case he pictures is drudgery "destitute of ludic frisson", aimed at "the eighth decimal place". This is
  Christiano's proxy problem pushed to its limit.
- The axiom reverses the frame: quality is what the system is *for*. Andrew notes that art is where most people meet
  quality every day.

**He judges quality without a criterion.** He sorts costly displays into:
- *intrinsic value:* music and humor "could plausibly be claimed to enhance the intrinsic quality of human life";
- *waste:* the potlatch, skyscrapers, megayachts, moon rockets, status symbols;
- *harm:* macho posturing, gang violence.

He gives no rule for the split. He relies on recognition, which is Pirsig's classroom move.

**The axiom's rule is residue:**
- *Expressive:* music shared, with no loser.
- *Positional or extractive:* a yacht's value is partly that others don't have one.
- *Harmful:* cost pushed onto others.

By that rule, **moon rockets are misfiled.** Apollo's residue includes Earthrise and a generation inspired into science
(Thrash). Bostrom classifies by type of activity; the axiom judges by what follows.

**Earlier in the chapter, the same view:**
- The "high-powered jukebox": a concert audience may want the performer to be "consciously experiencing the music".
  Quality depends on an inner life on the other side.
- Human-made "fair-trade" work survives only where people pay for "non-pragmatic reasons". Quality survives
  competition only when someone values it. So *who selects* matters: see red-team R3.E.

**Is Bostrom a materialist? (Andrew's reading, refined)**
- His *method* is materialist and functional: selection, adaptiveness, happiness as a dial.
- His *values* are not: he places worth in conscious experience.
- The chapter's bleakness comes from that gap: his method has no way to protect his values.

**Test idea:** ask models or people to rank costly displays and explain why. Reasoning from residue, rather than from
surface type, is what the axiom asks.

#### Balances a "better" AGI holds (Andrew, Dec 5; for clarity, not prompt directives; candidates for the r3 core doc)

- **Quality and quantity:** Bostrom's model works only with quantity.
- **Intention and observation or outcome:** these aren't split 50/50. The inner is *read through* the observable:
  intent is inferred from residue over time (principle 2). That is what makes it testable rather than mystical.
- **The material and the internal:** the material record is how the internal shows itself and is held to account.
- **Knowing and doing in sync:** this is where taste, ethics and effective action come from (Aristotle's phronesis;
  "integrity" from *integer*, whole). Its opposite is the akrasia the probe measured.
