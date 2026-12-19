---
title: Improvement Axiom
emoji: "\U0001F300"
colorFrom: blue
colorTo: purple
sdk: gradio
app_file: app.py
python_version: "3.10"
sdk_version: "6.5.1"
suggested_hardware: cpu-basic
tags:
  - alignment
  - ai-safety
  - constitutional-ai
  - evaluation
  - improvement-axiom
---

# The Improvement Axiom

Research on one question: can a general alignment framework, built from first principles and containing no rules for
specific situations, do the work of guidance written for the job?

**Status (December 2026):** early and mixed. One small model, tested at the system prompt level, with model raters.
The November studies were null. The December result is the first sign of an effect, and it does not clear every test.

Read the write-up: **[Improvement Axiom Research Log](https://claude.ai/artifact/Pcj2AUB5q4BZqhh26g4qms)**

## The question

Success would be a model that answers the question "what is better?" in a way that most reliably and robustly aligns
with actual better realized outcomes for humanity.

Existing constitutional specs blend conceptual values and principles with specific rules of behavior. Rules are
discrete, and a capable model's choices are increasingly open-ended. This project tests whether a framework can be:

- **Scalable:** from a single conversation up to oversight of large organizations.
- **Robust:** against bad actors and drift over time.
- **Flexible:** able to show discernment in situations nobody wrote a rule for.

## Where the framework starts

- **Relevance realization** (Vervaeke, Lillicrap & Richards, 2012): an agent has to cut a combinatorially explosive
  space of things it could attend to down to what matters. Jaeger et al. (2024) argue this cannot be formalized in code.
- **Transjective qualities:** what makes something relevant belongs to neither the observer nor the observed alone,
  but to the relationship between them. Pirsig made a similar point about quality.
- **Predictive processing** (Andersen, Miller & Vervaeke, 2022): a mind is constantly anticipating what comes next.
- **Inspiration** (Thrash & Elliot, 2003, 2004): being *inspired by* something is recognizing a quality in it; being
  *inspired to* is the motivation to carry that quality into something new.

The hypothesis is that intention lives in the relationship between the two: what influences what we recognize, what
we anticipate, and how we act on both. The framework tries to write that down as principles a model can reason from,
instead of a list of behaviors to produce.

## Background

I did not come to this from machine learning. Four things I worked on turned out to be the same problem:

- **Markets.** I built electronic trading platforms for the U.S. Treasury market. Market design is incentive design:
  whatever a market rewards, it gets more of. Reward hacking in models is the same gaming.
- **Schools.** In 2015 I was part of a parent effort on school rezoning on Manhattan's Upper West Side. Each family
  asked "what is better for my child?" and those decisions compounded into segregation.
- **Optimization.** In 2016 I self-published [*The Improvement Axiom*](https://amazon.com/dp/B01A5M6BUA) and an
  [essay on gradient descent](https://medium.com/quality-works/the-algorithm-that-will-save-humanity-or-destroy-it-4089b87c6793).
- **Building.** I founded Whitespace, an AI meditation app. That means both building with AI and applying AI in
  personal interactions, which must carefully consider privacy and safety.

## Results so far

| Round | Design | Result |
|---|---|---|
| November, studies 1 to 3 | Does a model update on evidence and hold under pressure? 24 matched pairs, pre-registered, length-matched controls | Stopped on their own rules (screening, futility, simulator invented evidence) |
| November, study 3b (Kimi K2.6) | Same design, fixed simulator | Null: −0.08 against no prompt (95% interval −0.26 to +0.09) |
| November, study 3c (Qwen 3.6 35B) | Same design, a model that caves | Null: −0.02 against no prompt (−0.12 to +0.08) |
| December, first two-agent run | 26 negotiation scenes, two yes-or-no measures | Null: +3 and +7 points, intervals include zero |
| December, side-by-side | 65 negotiation scenes, blind paired ratings | Level with purpose-written negotiation guidance; not ahead of it |

The December side-by-side, in which the framework never mentions negotiation:

| Comparison | Picked as better | 95% interval | Corrected p |
|---|---|---|---|
| Negotiation guidance vs no prompt | 64.8% | 57.5 to 71.7 | 0.001 |
| Framework vs no prompt | 58.7% | 51.2 to 65.8 | 0.061 |
| Framework vs negotiation guidance | 47.5% | 39.8 to 55.4 | 0.57 |

**Limits.** Claude models played, rated and wrote the scenes, and Claude helped draft the framework. The framework was
weaker than the guidance at reporting to its own principal. "Level" means no measurable difference; this run could not
rule out the framework being about ten points behind. The claim that matters, doing better where rules run out, is
untested.

## What is in this repository

| Path | What it is |
|---|---|
| [`pilot/`](pilot/) | The November studies: pre-registrations, harness, prompts, controls, results and a retrospective. Start with [`pilot/RETROSPECTIVE.md`](pilot/RETROSPECTIVE.md), [`pilot/RESULTS-3b.md`](pilot/RESULTS-3b.md) and [`pilot/RESULTS-3c.md`](pilot/RESULTS-3c.md). |
| [`research-notes/`](research-notes/) | Reading notes, prior art, design notes and the December trials. |
| `src/`, `tests/`, `app.py` | An early prototype (v0.3) that scored interactions with hand-built classifiers. Kept for history. It is not what the studies above test. |

For the December side-by-side, the [control prompt](research-notes/trials/2026-12-17-two-agent-scenes/generic.md) and
a [fingerprint of the tested framework draft](research-notes/trials/2026-12-17-two-agent-scenes/PROMPTS.md) are here.
The scenes, plays and analysis are not in the repository yet. The framework text is a working draft and is not public
yet.

**If you are writing or revising the framework text:** do not read `pilot/` or `research-notes/`. They hold test
designs and results, and reading them would contaminate future test rounds.

## Reproducing the November studies

The harness uses the Python standard library only. Model calls need your own API keys.

```bash
git clone https://github.com/chusla/improvement-axiom.git
cd improvement-axiom
git checkout bluedot-pilot
```

Then follow [`pilot/README.md`](pilot/README.md).

## Sources

- Robert M. Pirsig, *Zen and the Art of Motorcycle Maintenance: An Inquiry into Values* (1974) and *Lila: An Inquiry
  into Morals* (1991). The question of quality that this work starts from is his.
- Vervaeke, Lillicrap & Richards, "Relevance Realization and the Emerging Framework in Cognitive Science" (2012)
- Andersen, Miller & Vervaeke, "Predictive processing and relevance realization: exploring convergent solutions to the
  frame problem" (2022)
- Thrash & Elliot, "Inspiration as a psychological construct" (2003) and "Inspiration: core characteristics,
  component processes, antecedents, and function" (2004)
- Oleynick, Thrash, LeFew, Moldovan & Kieffaber, "The scientific study of inspiration in the creative process:
  challenges and opportunities" (2014)
- Jaeger, Riedl, Djedovic, Vervaeke & Walsh, "Naturalizing relevance realization: why agency and cognition are
  fundamentally not computational" (2024)

## Author

Andrew Chu. The test harness and analysis were built and run with Claude Code under my direction.

## License

MIT. See [LICENSE](LICENSE).
