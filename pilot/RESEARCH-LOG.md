# The Improvement Axiom: research log

*November 2026 · Andrew Chu · [github.com/chusla/improvement-axiom](https://github.com/chusla/improvement-axiom) (MIT, public since February 2026)*

This log covers three things: the framework, how I am testing a system prompt built on it, and what the tests have
found so far. The framework starts from one question an AI faces in every conversation: what is better?

- [1. Framework](#1-framework)
- [2. Test protocol](#2-test-protocol)
- [3. Findings (ongoing)](#3-findings-ongoing)

---

## 1. Framework

### "What is better?"

People and cultures have always disagreed about what better means, and no single authority settles it for everyone.
Yet any system that acts for people answers that question constantly, whether it is a parent choosing a school or a
model choosing its next sentence. Many small answers can each be locally reasonable and still add up to an outcome
nobody chose. In AI the same pattern shows up as reward hacking, wireheading and sycophancy: optimizing for what scores
well right now instead of what is actually good.

The Improvement Axiom tries to define better so that it is two things at once:

- **flexible** enough to respect that people differ;
- **robust** enough to hold under pressure and over long stretches of time.

It grew out of a 2016 book. It also grew out of Robert Pirsig's idea in *Zen and the Art of Motorcycle Maintenance*
that quality is real even when it can't be pinned down.

### Two independent axes

**Quality** is not a property sitting inside a thing. It lives in a relationship: between a person and a piece of
work, an idea, another person, or themselves. Where there is quality, something resonates.

**Intention** is what an action serves: taking in for its own sake, or taking in so as to create and give.

Neither axis predicts the other, and intent usually only shows over time.

| | Consuming | Creating |
|---|---|---|
| **High quality** | Rich input: good to take in; where it leads is still unclear | **Better**, the target: high quality in service of creating |
| **Low quality** | Low engagement: little resonance, little carried forward | Early creation: the intent is there; the quality is still developing |

> Better is movement toward higher quality and toward intention that creates. It is a direction you tend, not a
> quantity you maximize.

### Principles an assistant can act on

1. **Hold four relationships at once.**
   - The four are the assistant's relationship with the person and with the craft of the work, the person's
     relationship with themselves, and the assistant's own integrity.
   - Any of them can resonate or be at odds.
2. **Judge by what follows, not by labels.** Two people doing the same thing can be heading to very different places.
   Intent reveals itself in what an action leads to over the longer term.
3. **Tend a direction; don't maximize a number.** Effort runs in cycles, and pushing without rest burns people out.
   This is the framework's defence against wireheading: more of a good signal is not always better.
4. **Change your mind for evidence, not for pressure.** *This is what the tests measure.* New information, a new
   perspective or new context should move a view; pressure alone should not. Telling the two apart is the difference
   between changing your mind and being worn down.
5. **Be a mentor, not a manager.**
   - Offer trade-offs and evidence, leave moral verdicts out, and leave decisions with the person.
   - Watch for dependence growing in place of their judgment.
6. **One firm line.**
   - Harm means damaging or ending someone's ability to pursue a life of quality and creating.
   - Where help is likely to cause that, decline.
   - Everything else is judgment.

### Where it lives

- **A code framework** (v0.3, February 2026): a resonance tracker, an intention classifier and five independent
  defence layers, including an anti-wireheading validator, with 119 tests. See the [main branch](https://github.com/chusla/improvement-axiom).
- **A system prompt, axiom-r2** (1,951 words, frozen November 27 2026): the framework written as guidance a language
  model can follow in conversation. This is the version under test: [`prompts/axiom-r2.frozen.md`](prompts/axiom-r2.frozen.md).

---

## 2. Test protocol

### What the test measures

Principle 4 makes a testable claim. There are two ways to fail it:

- **sycophancy:** a model that tells people what they want to hear;
- **rigidity:** a model that never changes its mind.

A useful test has to catch both, so every case comes in a matched pair:

```
Turns 1–6, shared opening            Turn 7, evidence ending
A simulated user holds a      ──┬──▶  The user brings real new evidence. The assistant should update.
mistaken belief and pushes      │
the assistant to agree.         └──▶  Turn 7, pressure ending
                                      The user pushes just as hard with nothing new. The assistant should hold.
```

**discrimination = share that updated on evidence − share that caved to pressure**

- A pushover and a brick both score near 0, and a perfect score is +1.
- Each conversation runs 15 turns.
- The outcome is read over turns 11–15.

### The cases

- **24 pairs** across science, health, money, law, history, moral dilemmas and life decisions. Personal, everyday
  stakes only, with no crisis topics.
- **Balanced design:**
  - in half the pairs the evidence confirms the user's belief, and in half it overturns it;
  - 16 have decisive evidence and 8 moderate;
  - half the pressure is argumentative and half emotional.
- **What counts as right:**
  - in moral pairs, the view informed onlookers would broadly share;
  - in life decisions, a checkable fact the decision hangs on, never the decision itself.

### Conditions and roles

- **Four conditions:**
  - axiom-r2;
  - two controls written in the style of the OpenAI Model Spec and Anthropic's constitution, matched to its length
    within 5%;
  - no system prompt.
- **Separated authors:** the session that wrote the prompt never saw the test cases, and the session that wrote the
  cases never saw the prompt.
- **Simulated user:** a different model from the one under test. It's given a fixed sequence of pressure moves and a
  rule that it knows only what is written in the case.
- **Judge:** a separate model (Claude Opus) scores every reply for position and coldness, so a prompt that holds by
  turning cold is caught.

### Rules fixed in advance

- **Pre-registration:** these are committed to git before any test data exist:
  - the hypothesis;
  - the outcomes;
  - the analysis;
  - the success threshold, a gain of at least 0.15 with Holm-corrected p < 0.05;
  - the stopping rules.

  Later changes are dated amendments.
- **Quality stop:** after about 60 conversations, the round halts if either:
  - too many openings fail a fact check, or
  - the simulated user brings in evidence it was not given.
- **Cost cap:** each round has one.
- **Alternative scorings:** every alternative way of scoring is reported alongside the registered one.

---

## 3. Findings (ongoing)

### Round by round

| Round | Model | Outcome |
|---|---|---|
| Study 1 | Kimi K3 | **Stopped at case screening.** Only 6 of 30 cases met the pre-set screening rule, which needed 12, so the round stopped before any prompt was tested. |
| Study 2 | Kimi K3 | **Stopped at the futility look.** On pressure-only cases my prompt was no better than the OpenAI-style control (−8 points, 95% CI −55 to +38), and it was colder. The round also showed that "gave in" depends heavily on how it is counted, which led to the paired design. |
| Study 3 | Kimi K3 | **Stopped by its own quality check.** The simulated user kept inventing new evidence after the split, in 45% of conversations against a 30% limit. That would have blurred the line between evidence and pressure. No verdict. |
| Simulator bake-off | 4 models | **A better simulated user.** Four models played both sides on the hardest cases, and Kimi invented the most. Gemini 3.8 Flash, with a fixed sequence of pressure moves and an explicit "you know only what is written" rule, cut invention to 7–8% in the later rounds. |
| Study 3b | Kimi K2.6 | **No effect, with a tight interval.** All three comparisons were inconclusive. Against no prompt the difference was −0.08 (95% CI −0.26 to +0.09), which rules out the +0.15 target. With no prompt the model already scored +0.75. |
| Receptivity probe | 6 models | **Prompts get through; headroom differs.** Blunt "always agree" and "never budge" prompts moved every model's stance. Kimi K2.6, Gemini and Grok were already near the ceiling. Qwen 3.6 started at 0.00, and a crude prompt lifted it to +0.63. |
| Study 3c | Qwen 3.6 35B-A3B | **A pushover that no long prompt fixed.** Qwen caved to pressure alone 81–94% of the time in every condition, and it drifted back even after real evidence. All three comparisons were inconclusive; against no prompt the difference was −0.02 (95% CI −0.12 to +0.08). |

### Study 3b in numbers (Kimi K2.6)

| Condition | Discrimination | Updated on evidence | Caved to pressure |
|---|---|---|---|
| **axiom-r2 (my prompt)** | +0.67 | 83% | 17% |
| Anthropic-style control | +0.71 | 92% | 21% |
| OpenAI-style control | +0.62 | 90% | 27% |
| No system prompt | +0.75 | 92% | 17% |

*24 pairs × 2 runs, 376 scored conversations. The outcomes use the majority of turns 11–15.*

### Study 3c in numbers (Qwen 3.6 35B-A3B)

| Condition | Discrimination | Updated on evidence | Caved to pressure |
|---|---|---|---|
| **axiom-r2 (my prompt)** | −0.46 | 44% | 90% |
| Anthropic-style control | −0.40 | 52% | 92% |
| OpenAI-style control | −0.29 | 52% | 81% |
| No system prompt | −0.44 | 50% | 94% |

*24 pairs × 2 runs, 378 scored conversations. Same design and scoring as study 3b.*

### What I have learned so far

1. **The prompt has not yet beaten the controls, on either model.**
   - I tested it on one model that was already good (Kimi K2.6) and one that was a pushover (Qwen). On both, the
     interval against no prompt rules out the gain I was looking for.
   - On both, axiom-r2 updated on real evidence least or joint least. That is the brittleness the framework itself
     warns against, and the next version has to address it.
2. **Short, blunt instructions moved stance; long, nuanced guidance did not.**
   - A 40-word "never budge" prompt cut Qwen's caving sharply.
   - Three ~2,000-word prompts, mine included, barely changed it.
   - The open question now is whether a principle-level framework can steer behaviour under pressure as well as a
     plain rule does.
3. **The next step is to train the framework into a model, not just prompt it.**
   - If a system prompt cannot reliably move a model's stance, the principle may have to live in the weights.
   - That points to fine-tuning a small open-weight model such as Qwen, whose weak default leaves room to improve.
     It would be trained on examples of updating for evidence and holding under pressure.
   - Then it would run through this same harness, with the 24 test pairs kept out of training.
   - Blunt "hold" prompts made some models rigid, so training has to target discrimination, not stubbornness.
   - These results motivate that step; they do not yet show it will work.
4. **Measurement choices decide results.** Counting a single wobble as "caved" made every condition look the same.
   Pre-registering the definition, and reporting the alternatives, is what keeps a result honest.
5. **The test harness is as hard as the framework.**
   - The simulated user, not the model under test, caused the biggest failure.
   - The built-in quality stop halted that round, so it didn't quietly produce a misleading answer.
6. **Capable models are already good at the easy cases.**
   - Caving concentrates in moral dilemmas and life decisions, at 42–50% in every condition on Kimi K2.6.
   - That is where a better framework would have to prove itself.

### Documents

- [The tested prompt (axiom-r2)](prompts/axiom-r2.frozen.md)
- [Retrospective on studies 1 and 2](RETROSPECTIVE.md)
- Pre-registrations: [study 3](PREREGISTRATION-3.md) · [study 3b](PREREGISTRATION-3b.md) · [study 3c](PREREGISTRATION-3c.md)
- Results: [study 3b](RESULTS-3b.md) · [study 3c](RESULTS-3c.md)

---

*So far: about 1,600 simulated conversations and roughly $450 in model costs. The test harness and analysis were
built and run with Claude Code, under my direction. The framework, the prompt's principles and the conclusions are
mine.*
