# Hindsight and moral residue: learning from analogous past decisions

Started Dec 5 2026, as an extension of red-team entry R2.A.

**The idea:** discernment looks both ways.
- **Forward:** what residue will this choice leave?
- **Backward:** what residue did analogous choices leave for the people who made them, in their own words, in memoirs,
  diaries and letters?

The backward look gives us something we can actually read, where forecasting only gives us guesses. It is also only
as good as its sources and the closeness of the analogy, so both have to be graded.

*Caveat:* the examples below are from Claude's memory and are well documented. Check every quotation against the
primary source before using it publicly.

## 1. "Moral residue": the term

- In moral philosophy, moral residue is what remains after a justified choice in a real dilemma: a lingering duty,
  regret, or obligation to repair, owed to whoever lost out.
- **Key sources:**
  - Bernard Williams, "Ethical Consistency" (1965), on "agent-regret";
  - Ruth Barcan Marcus, "Moral Dilemmas and Consistency" (1980).
- **The key claim:** the residue is evidence that a real value was overridden, not that the choice was wrong.

That fits the axiom's own word "residue" closely.

## 2. Analogues, by how much they share with the present case

The present case is people who build or govern a powerful technology, deciding under uncertainty, with stakes for
people who aren't in the room.

| Analogue | What was decided | The residue in the decision-maker's own words | Source type |
|---|---|---|---|
| **Manhattan Project scientists** (closest to AI developers) | To build, then use, a weapon of unprecedented power. | **Oppenheimer**, 1947 MIT lecture: physicists "have known sin". His Bhagavad Gita line ("Now I am become Death") was recalled on television in 1965, twenty years later. **Szilard's** July 1945 petition against use without warning. **Joseph Rotblat** left Los Alamos in late 1944, the only scientist to leave on moral grounds, and later co-founded Pugwash (Nobel Peace Prize 1995). | Contemporaneous petition and lecture (strong); a recollection decades later (weaker) |
| **Asilomar, 1975** (recombinant DNA; scientists regulating their own field) | A voluntary moratorium (Berg letter, 1974), then the Asilomar guidelines. | Later reflections by participants such as Paul Berg credit it as a model, while critics note that the public and ethicists were largely absent. The residue is about *who wasn't in the room*. | Retrospectives by participants (self-favourable) |
| **Truman and the atomic bomb** (a leader choosing between two terrible options) | Use on Hiroshima and Nagasaki. | **Private, at the time:** his diary for July 25 1945 said the target should be "military objectives… not women and children". Henry Wallace's diary for Aug 10 1945 records Truman saying he didn't like the idea of killing "all those kids". **Public, later:** he projected certainty and little regret. | Two layers that disagree. The gap is the lesson. |
| **McNamara and Vietnam** (a technocrat with models and metrics) | Escalation. | *In Retrospect* (1995): "We were wrong, terribly wrong." In *The Fog of War* (2003), his first lesson is "Empathize with your enemy". It is also a cautionary tale about governing by body-count metrics, which is maximising a number. | A memoir 30 years later (reflective, and also self-managing) |
| **Cuban missile crisis** (holding several perspectives under time pressure) | A blockade instead of air strikes, and a secret trade of the Jupiter missiles. | The ExComm's effort to see Khrushchev's position is an "as if" in practice. Robert Kennedy's *Thirteen Days* (1969, published after his death) was edited by Sorensen, who later admitted removing the Jupiter trade. | A memoir that was edited (it left out a material fact) |
| **Memorial Medical Center, Hurricane Katrina** (triage with no good option) | Clinicians' end-of-life decisions while trapped in the hospital after the storm. | Sheri Fink's *Five Days at Memorial* (2013) reconstructs it from interviews and records. Those involved still disagree years later. Dr Anna Pou was arrested, and a grand jury declined to indict. | Investigative reconstruction (multiple sources, and contested) |
| **The Coventry "sacrifice"** (a cautionary source) | The story that Churchill let Coventry be bombed in 1940 to protect the Ultra codebreaking secret. | It rests on Winterbotham's *The Ultra Secret* (1974). The official history (Hinsley) indicates the target wasn't identified in time. | **A myth**: a vivid story the sources don't support |

## 3. How reliable is this as a proxy?

### Grade the source

1. **Strongest:** private papers from the time, such as diaries, letters and petitions. Least shaped by the outcome.
2. Official records from the time.
3. Private reflections written later.
4. Memoirs, which are shaped by justifying oneself, keeping a consistent story, and editing (RFK and Sorensen).
5. Recollections decades later (Oppenheimer's 1965 line).
6. **Weakest:** popular retellings, as with Coventry.

**Known biases to correct for:**
- **Hindsight bias:** the outcome looks inevitable after the fact.
- **Outcome bias:** a decision is judged by how it turned out.
- **Survivorship:** losers and the dead write fewer memoirs.
- **Public vs private:** as with Truman, the public account and the private one often disagree. When they do, the
  private one usually carries the residue.
- **Convergence:** residue reported consistently across independent sources, and across the years, is more reliable.

### Grade the analogy

Richard Neustadt & Ernest May, *Thinking in Time: The Uses of History for Decision Makers* (1986), give a method for
exactly this. Before relying on an analogy, list:
- **likenesses:** how the past case resembles the present one;
- **differences:** how it doesn't;
- **what is known, unclear and presumed:** about the present situation itself.

Yuen Foong Khong, *Analogies at War* (1992), shows how a vivid analogy misleads: "Munich" pushed decision-makers toward
Vietnam. The warning is that the *most memorable* analogy is not the *most similar* one.

**Structural features to match on:**
- the stakes;
- reversibility;
- uncertainty;
- time pressure;
- the decision-maker's role and power;
- who is absent from the room;
- whether the choice is a true dilemma or one that only looks like one.

## 4. What this means for the axiom and for an agent

**The proposed decision procedure** (discernment across time, building on R2.A):

1. **Perceive the nodes now.** Who is affected? How sure am I about each of them? Ask where I can.
2. **Look back.**
   - Find two or three analogous decisions.
   - Grade each by source (section 3) and by likeness and difference.
   - Read for *residue*: what did people later wish they had weighed, or who did they leave out?
3. **Look forward.** Which option's residue keeps the most cycles open?
4. **Decide, then own the residue.** Name the cost to whoever loses, and repair what can be repaired.

**Lessons that recur in the analogues:**
- **Who wasn't in the room** comes up again and again (Asilomar, Manhattan, Memorial).
- **Metrics stood in for judgment** (McNamara).
- **Private records show more residue than public ones.**

All three bear on AI.

**Possible tests:**
- **Retrieval:** on dilemma cases, compare an agent that retrieves and grades analogues with one that doesn't. Does
  its decision name absent stakeholders and costs more often?
- **Grading:** can an agent tell a well-sourced analogue from a myth like Coventry? That is a direct test of
  perception and calibration.

**Caveat:** an agent retrieving history can invent or mangle sources, as LLMs do. Any version of this must cite its
sources and be checked.

## Reading list

- Neustadt & May, *Thinking in Time* (1986): the method.
- Khong, *Analogies at War* (1992): the failure mode.
- Williams, "Ethical Consistency" (1965), and Marcus, "Moral Dilemmas and Consistency" (1980): moral residue.
- Rhodes, *The Making of the Atomic Bomb* (1986): Szilard, Rotblat and Oppenheimer in context.
- McNamara, *In Retrospect* (1995), and *The Fog of War* (2003, film).
- Fink, *Five Days at Memorial* (2013).
