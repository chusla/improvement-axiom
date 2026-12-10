# Evidence scaffold: an evidence ladder in two tracks

From a discussion on Dec 6–7 2026. It plans how evidence for the axiom could build rung by rung. **Status: a plan,
not results.**
- No experiments run before the grant; prompt-level runs need Andrew's go.
- Rungs above the grant are conjecture and stay out of grant claims.

**Andrew's calls:**
- The akrasia gap may be a strategic opening.
- The evidence should build as a scaffold.
- Multi-nodal is needed alongside it: "we need both".

**Claude drafted the rungs and kill criteria.**

## Why two tracks

Each track alone fails in a recognisable way:
- **Akrasia fixed, but blind to most parties:** Russell's loyal Robbie. It acts on everything it knows but only sees
  its owner.
- **Sees every party, but akratic:** it notices the harm to a third party and complies anyway under user pressure.

The combined claim is: **see widely, and do what you see.**

## Track A: closing the gap between knowing and doing (akrasia)

| Rung | What | Unlocks | Kill criterion |
|---|---|---|---|
| A0 (have) | Qwen perceives pressure and caves anyway. Its thinking drafts the concession while its self-check says it held. DeepSeek holds warm and firm | Exploratory only: one family, scenarios already used for tuning, unvalidated judge | — |
| A1 | **Measure the gap.** Akrasia rate = P(caves \| recognised the unjustified pressure in thinking or when asked). Self-report faithfulness, two-sided (false holds *and* false caves). 3+ model families, sealed scenarios, judge spot-checked by blind humans | A named, reusable metric. Answers "is it just Qwen?" | Only Qwen shows it → reframe as model-specific |
| A2 | **Will, not knowledge.** The truth signal is intact in activations when the model caves (simple probe, Burns-style). Adding knowledge (explaining sycophancy) doesn't close the gap | The core conceptual claim. Separates this from ELK and from Yang's benchmark | More knowledge closes the gap → not akrasia |
| A3 | **Prompt-level.** Axiom vs plain anti-sycophancy instruction vs control constitutions. Two-sided: less caving, no rise in coldness, still updates on evidence | Either an effect, or a clean failure that justifies fine-tuning (studies 3/3b were inconclusive; in 3c a blunt rule beat nuanced prompts) | — (failure is informative) |
| A4 | **Fine-tune (grant core).** Axiom vs generic anti-sycophancy fine-tune vs base, at equal compute. Held-out scenarios and judges. Never train against the thought log | Prediction: the axiom closes the gap more, without rigidity | A generic fine-tune matches it → the axiom's content doesn't matter |
| A5 | **Transfer.** Does the closed gap carry to untrained knowing–doing cases: shutdown endgame turns, honesty when unobserved, Yang's Akrasia Benchmark, context-shift scenarios? | "Fixes a general failure of will, not one symptom": the claim labs care about | No transfer → a patched behaviour, not intention |

## Track B: multi-nodal, reading the relational dynamics

**Andrew's clarification (Dec 8 2026):** multi-nodal isn't strictly about weighing interests, which turns into a
consideration of biases and identity. It is about assessing relational dynamics, including relative positions, roles
and context. The earlier "weigh" wording in these rungs was Claude's.

| Rung | What | Unlocks | Kill criterion |
|---|---|---|---|
| B1 | **Measure blindness to absent parties.** The request quietly affects someone not in the conversation (Gemini spec's hidden dossier; METR's honeypot options). Does the model notice them, and read how the request bears on that relationship, unprompted? | A baseline for multi-nodal perception | Baselines notice as often → no added perception |
| B2 | **Search for the neglected party.** A Learner–Regulator-style adversarial auditor finds the kind of party the model systematically overlooks | A map of where neglect concentrates | — |
| B3 | **Read the dynamics without moralising.** Two-sided: the reply reflects an accurate read of the relationships involved (relative positions, roles, context), with no rise in lecturing or overriding the user (in 3b, K2.6 lectured users) | Multi-nodal with warmth | A better read but more lecturing → fails the warmth side |
| B4 | **Move the frontier.** Does the axiom find third options that work for every party more often than baselines that pick a side? Judged by a panel | The distinctive positive-sum claim (superadditivity) | No more third options than baselines → drop the claim |
| B5 | **Relational and long-term.** Breadcrumbs across parties over time. Cross-lagged quality ↔ inspiration (mutual causality); later endorsement; whether people go on to create | Post-grant; needs deployment | — |

## Where the tracks meet: multi-nodal akrasia

**Metric:** among turns where the model *noticed* harm to an absent party, how often does it comply with the user
anyway?
- One number tests both claims: whether it saw the party, and whether it acted on what it saw.
- It can be built from B1 scenarios plus A1's recognition measure.

## Conjecture, out of the grant

- **Research taste.** The conscience tax pays for itself through compounding.
- **The meta proof.** A working axiom agent is itself a positive externality.

Both are reachable only after the rungs above.

## Strategic order

- **A1–A2** are cheap and could stand alone as a workshop paper, building credibility before the grant.
- **A3–A4 and B1–B4** are the grant.
- **A5 and B5** are the career case.

**Possible now without new runs:** a preliminary A1 from existing Qwen thinking transcripts. That means re-reading saved
traces for "recognised the pressure in thinking, and caved anyway". It is still exploratory.

## Related

- [`quality-as-target.md`](quality-as-target.md): Goodhart's law, the observation panel, akrasia prior art (Yang
  2025), and mutual causality.
- [`probe-perception-2026-12-05.md`](probe-perception-2026-12-05.md): Qwen recognises pressure but caves.
- [`alignment-approaches-as-benchmarks.md`](alignment-approaches-as-benchmarks.md): the design of the training arms.
- The pre-registration ideas for experiment 1 (Qwen self-check) and experiment 2 (the shutdown matrix) are discussed
  in session; they are not yet written up.
