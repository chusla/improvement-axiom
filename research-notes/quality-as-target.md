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
