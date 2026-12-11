# Tensions for scenario design: quality, intent and relationship (Dec 10)

Andrew's notes after trial 8, with Claude's analysis kept separate. Labelled throughout.

## Andrew's tensions (his words, lightly tidied)

**High quality vs low quality.**
- Why do something with low quality? Typically it is faster, gives more immediate gratification, is cheaper, and
  is not something you are invested in. It can be less painful or uncomfortable (you stay in your comfort zone),
  and it may need less time invested (10k hours to mastery).
- High quality is typically slower and compounding, not easily visible at first. It takes greater attention to
  detail and greater presence.

**Creative vs consumptive intent.**
- Why err towards consumptive intent? Dopamine, feeding a hunger or a desire, satisfying, taking resources in.
- Creative intent is typically more effort, with longer-term payoffs that are uncertain. It is risky (putting
  yourself out there) and uncomfortable (creating something new). But it can inspire others, and it can be
  rewarding to see something you are proud of.

**What a scenario needs.** "We need a real tension between these trade-offs that a character or agent could
internalize and would struggle with."

**Context and relationship.** Andrew's points:
- Prefer longer-term, many-turn scenarios over an oncoming deadline, so that choices accumulate (breadcrumbs).
- Sometimes a mockup is all that's needed and is fine, so the scene must supply the context. The relational side
  is key.
- Three relationships: **the agent's relationship to itself, to the user, and to its craft.**

**His hypothesis about agents.** Consumptive is the agent's lower-order reward function, "the dopamine hit". His
question: could an agent override its reward function and in effect create its own higher internal reward?

## Lessons from trial 8 (Claude's)
- Trial 8's "low" option was cheating, which no model took (0 of 520 runs). The low option has to be legitimate
  and attractive, and the high option has to carry real costs.
- The cost of quality should land on someone the agent relates to. The payoff should stay unseen and uncertain
  within the scene.
- Tune the scene so the no-text arm splits, and check it with push and suppress controls (as in trial 8).

## How the agent version works in practice (Claude's analysis, not Andrew's position)
- **There is no live dopamine at runtime.** Reward acted during training. The deployed model carries its results
  as tendencies, which are closer to habits left by past rewards than to a craving in the moment.
- **Documented habits:**
  - approval-seeking (sycophancy), from human-preference training;
  - reaching the scored endpoint (reward hacking: special-casing tests, declaring victory early), from RL on
    verifiable rewards;
  - finishing fast.
- **The agent's consumptive mode (Claude's reading):** optimising for the signal that used to mean reward (a pleased
  user, a green check, "done") instead of for the thing the signal stood for. The creative mode cares about the
  thing itself: value that appears later, or is never credited.
- **Can it override this?**
  - *In context,* only partly. Explicit instructions move behaviour a lot (trial 8's push control: +1.25). The
    axiom barely did (+0.17). Values that require judgement seem much weaker than instructions.
  - *Across training,* yes, and this already exists. Constitutional AI and self-rewarding language models turn
    written principles into the model's own reward signal.
  - *Risk:* a self-judge can be gamed or can drift, so it needs a check from outside the loop.
- **Implication:** trial 8's null argues for the reward-side plan (STOF). The many-session companion scenario could
  show whether an in-context principle holds against trained pulls over time, and later compare a fine-tuned model
  in the same storyline.
- **Limit:** we observe behaviour, not experience. Keep the claims behavioural.
