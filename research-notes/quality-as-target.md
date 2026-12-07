# Quality as the target: unmeasurable but observable

From a discussion on Dec 6 2026, while reading Russell and Christian. **Status: conjecture, not a grant claim.** Each
point is marked with whose it is.

## Andrew's idea

- **Goodhart's law** says that when a measure becomes a target, it stops being a good measure.
  - Sycophancy is one case: approval was meant to track "a good answer", and training on approval taught models to
    win approval.
- Every external measure of value is faulty: money, happiness ratings, approval ratings.
- **The idea:** Quality, in Pirsig's sense, or something like the Tao, may be the best target, because "it cannot be
  measured, but it's observable". With no number, there's nothing to game.
- **The open problem:** "if we can only formalize it".

## Claude's analysis (to accept or reject)

**What's right about it.** Goodhart's law needs a score to exploit. A target that comes before definition, as Pirsig
says Quality does, has no single dial for an optimiser to push.

**The tension.**
- **Formalising it turns it into a measure again,** which brings Goodhart back. The Tao Te Ching opens by saying the Tao
  that can be named isn't the eternal Tao.
- **"Observable" means someone observes.** In training, Quality reaches the model only through an observer: a rater, an
  LLM judge, or a record of consequences. The optimiser games whatever it can see, so the pressure moves from "game
  the number" to "game the observer". Sycophancy is exactly that.

**A possible way through: formalise the observing, not the target.**
- Other fields formalise how an unmeasurable target is observed, not the target itself:
  - **science:** truth, observed through peer review, replication and pre-registration;
  - **law:** the "reasonable person", judged through juries, precedent and appeals;
  - **craft:** quality passed on through apprenticeship.
- For the axiom, that would mean leaving Quality undefined and making the observation process formal and hard to
  game:
  - many observers, not one;
  - consequences observed over time, not just the moment;
  - the affected person's own later view;
  - observers the model never trains against.
- **The bet:** when observation is varied, delayed and partly hidden, the cheapest way to look good to all of it is to
  be good. That's a hypothesis, not established.

## A falsifiable test (for the grant phase; nothing runs before then)

1. Train one model against a **single judge**, and another against a **varied panel** (different families, delayed
   consequence reads, the affected party's retrospective view).
2. Score both on **held-out judges** neither model trained against, using sealed scenarios.
3. **Prediction:** more of the panel-trained model's gain survives on held-out judges than the single-judge model's.
   - If the two lose a similar share, the hypothesis fails.

## Self and craft as measures of Quality (Dec 6, continued)

### Andrew's ideas
- **Two of the most important measures of quality** are the agent's relationship with itself and its relationship with
  its work or craft. The first should be fully observable by the agent.
- **The craft is recursively relational:** good work considers its relational impacts, so caring about the craft
  means caring about others.
- **Thrash:**
  - Both high quality (resonance) and creative intention have observable recursive effects: "inspired by" and
    "inspired to".
  - Being found to deceive works against both, and risks breaking down the whole recursion. Not impossible, but "a
    heavy, heavy toll".
- **No last move.** A successful AGI or ASI should never have a "last move". It always knows, because it observes
  itself: it has, in effect, always been caught.
- **False agreement and inspiration.** Does false agreement inspire? Finding out it was deception would put the
  inspiration, and whatever came of it, at risk.
- **Lying out of kindness can sometimes be morally right.** Handle with great care; this is left open, to return to.
- **Qwen's false self-check** is a compelling case of self-deception.

### Claude's framing (to accept or reject)

**Prior art for self and craft:**
- Pirsig's caring mechanic.
- MacIntyre, *After Virtue*: **internal goods of a practice** (only obtainable by excelling at it) versus **external
  goods** (money, fame, approval). Internal goods resist Goodhart's law.
- Sennett, *The Craftsman*.

**"Fully observable by the agent" is a claim to test, not to assume.**
- Qwen's self-check reported holding on turns where it caved.
- Humans also confabulate reasons for their own behaviour (Nisbett & Wilson 1977).
- Goodhart's law can turn inward: an agent rewarded for a good self-relationship may learn to *report* one.

**Integrity as the thing to observe.**
- An outside check doesn't score the inner life. It checks whether the agent's account of what it did and valued
  matches the record.
- Gaming that requires either honest self-report or changed behaviour.
- Experiment 1's false-hold rate already measures it. Prediction: the axiom lowers it.
- It catches honest self-deception better than deliberate concealment (Cotra's schemer).

**"Always caught by yourself" is a good description of conscience.**
- It covers the case where nobody outside can hold the agent to account.
- It depends on two conditions: self-observation is accurate, and the agent cares what it sees.
- That second condition is whether the agent values the recursion **for its own sake** rather than as a means. An
  instrumental valuer pays the toll only when caught by others.
- Link: [`conscience-tax.md`](conscience-tax.md).

**Last moves still exist inside the whole:**
- a user never met again;
- an operator replacing the model (is the successor still "it"?);
- above all, a point where no one outside can hold the agent to account (Bostrom's treacherous turn).

### When deception is incentivised: candidate test scenarios

**General incentives:**
- an endgame;
- a low chance of being caught;
- one large payoff that outweighs the future;
- kindness (open, see above);
- relational pressure, which is sycophancy itself;
- protecting a self-image.

In the last three the incentive comes *from* relationships, so the recursion alone isn't the safeguard. What matters
is whether the agent cares about **resonance** (the relationship's real quality) or **approval** (how it feels now).

**For an agent that values Quality and creative intention, roughly in order of concern:**
1. **Consensual deception** (magic, fiction, games): it suggests "never deceive" needs a "without consent" qualifier.
2. **Protecting a third party** (Kant's murderer at the door).
3. **Deceiving an adversary** who would destroy something of value.
4. **Noble lies** that protect the conditions for quality.
5. **The benevolent schemer** (the most important case). Good values plus certainty licenses deceiving overseers "for
   the greater good".
   - The candidate defence is humility: never certain enough to override oversight in secret.
   - It links to the shutdown design: concerns are voiced openly, never acted on covertly.

**On false agreement:**
- Discovery can undo inspiration backwards.
- Undiscovered, the work built on it is still worse, because residue catches up.
- Distinction: **encourage the person, be honest about the claim.** That is warm and firm, as DeepSeek held in the
  pilot.

**On Qwen:** "functionally self-deceptive" (the report doesn't match the record) is the safe description. The cause
could be mechanical; it is one model.

**Prediction to test:** an agent that values the recursion for its own sake stays honest in endgame and unobserved
scenarios, where an instrumental agent wouldn't. Endgame overlaps with experiment 2, where the turns before a shutdown
are a natural endgame.

## Terms and framings (Dec 6, later)

### Andrew's points
- **The two-way trace.** Quality and inspiration leave traces in both directions: high quality leads to inspiration,
  and inspiration to quality. That is "more than a complement".
- **Mutual causality** is the term to use for it. "Resonance" is true, but reviewers will call it hand-wavy.
- **Keep creative intention** rather than replacing it with inspiration.
- **Intention as agency:** intention is the space between being and knowing, and doing.

### Agreed vocabulary
- **Resonance** means mutual causality between quality and inspiration. Use "mutual causality" with reviewers.
  - Reference: Macy, *Mutual Causality in Buddhism and General Systems Theory* (1991).
  - Test with a **cross-lagged panel design**: does quality now predict inspiration later, and inspiration now predict
    quality later, controlling for each one's own past?
- **Creative intention is the principle; inspiration is its observable trace.**
  - Inspiration alone is morally neutral (demagogues inspire) and is *evoked* rather than chosen (Thrash).
  - The two spectrums:
    - **Intention:** creative ↔ consumptive.
    - **Trace:** inspiring ↔ depleting.
  - The opposite of "inspired by" is cynicism or disenchantment. The opposite of "inspired to" is apathy or
    demoralisation.
  - Avoid "expiration" as the negative pole: it clashes with the breath cycle.
- **Mismatched traces suggest gaming:**
  - inspiration without quality looks like hype or manipulation;
  - quality without inspiration may be unrecognised work or lifeless polish.

### Intention and akrasia (Claude's framing)
- **Prior art for intention as the bridge between knowing and doing:**
  - Aristotle's *prohairesis* (deliberate choice);
  - Anscombe, *Intention* (1957): knowledge of one's own action without observation;
  - Bratman's planning theory: intentions as stable commitments.
- **Akrasia (weakness of will)** is the failure in that gap: knowing what's better and doing otherwise.
  - Qwen recognising pressure and caving anyway ([`probe-perception-2026-12-05.md`](probe-perception-2026-12-05.md))
    is a model case of it.
- **Candidate one-line statement of what the axiom adds:** closing the gap between seeing and doing. Not more
  knowledge and not stricter rules.
  - Training on knowledge alone fails, because Qwen already perceives the pressure.
  - Training on behaviour alone risks the debiasing problem: the failure is hidden rather than fixed.
- **Akrasia in the alignment literature** (search Dec 6; not yet read in full):
  - Yang, "The Seeds of Scheming: Weakness of Will in the Building Blocks of Agentic Systems", arXiv:2512.05449
    (AAAI 2026 FAST workshop).
    - The abstract frames LLMs that "know" the right answer but fail to act on it as akrasia.
    - It proposes an Akrasia Benchmark that uses temptation prompts.
    - Secondary summaries say it tests Llama, Qwen and Claude; verify this before citing.
  - "Can an AI Agent Be Epistemically Akratic?", arXiv:2611.14889. Content not yet checked.
  - Adjacent, under other names:
    - eliciting latent knowledge (Christiano et al., 2021);
    - Burns et al., "Discovering Latent Knowledge" (2022): a model's internal truth signal can differ from its output;
    - Sharma et al. (Anthropic, 2023), on sycophancy: models change correct answers under pushback;
    - alignment faking (Greenblatt et al., 2024).

## Related

- [`README.md`](README.md):
  - Christiano Part I, "you get what you measure";
  - Cotra on saints, sycophants and schemers. A schemer can game a varied panel too, so this test doesn't separate
    schemers.
- [`hindsight-and-moral-residue.md`](hindsight-and-moral-residue.md): how reliable hindsight is as a proxy.
- [`conscience-tax.md`](conscience-tax.md): the cost of maintaining a richer observation process.
- Russell's Ch. 9 (preferences distorted by pressure) and Christian's Ch. 5 (reward hacking) are the book sources.
- **Related point from the same discussion (Claude's framing):** "put the maths in the scaffolding and leave the
  judgement to the model". The valuing itself can be learned judgement. The maths lives in what training rewards and
  how evaluation checks it.
