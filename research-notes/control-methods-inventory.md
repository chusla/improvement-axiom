# Inventory: Bostrom's control methods (*Superintelligence*, ch. 9) and where the axiom stands

Started Dec 5 2026 for the future write-up "how the axiom builds on this but differs".

*Source check:* the list of eight methods and their one-line definitions were checked against Bostrom's own summary,
**Table 10 "Control methods"** (Synopsis, p. 170 in the EPUB+ Reader), on Dec 5. They match.
- **Stunting** also covers limiting the system's ability to affect its own key internal processes.
- **Indirect normativity** can rest on rule-based or consequentialist principles. What defines it is the indirect way
  of specifying them.
- **Augmentation** starts from "substantially human or benevolent" motivations.
- **Bostrom's own comment after the table:** don't simply rank the methods. Some can be combined, and a weaker method
  can still be worth adding to a stronger one. That supports pairing the axiom (motivation) with capability controls.

The "pitfalls" column is from Claude's memory of the chapter's discussion and has not been checked line by line. No
long quotations are used.

**Bostrom's split:**
- **Capability control** limits what the system *can* do.
- **Motivation selection** shapes what it *wants* to do.

The axiom is motivation selection, so most capability methods are complementary to it, not alternatives.

## Capability control

| Method | What it is | Bostrom's main pitfalls | Axiom: builds on / differs |
|---|---|---|---|
| **Boxing** | Physical isolation (no network, no actuators) and informational limits (narrow output channels, as in an oracle). | Human gatekeepers can be manipulated; information leaks; a fully boxed AI is less useful; certainty is impossible. | **Complementary, with a tension.** The axiom says quality is relational and an AI can't access it in isolation, so heavy boxing starves the very signal the axiom relies on. The axiom's version of safety is relationship that stays open, not isolation. |
| **Incentive methods** | Arrange the environment so good behaviour pays: integration among peers or a balance of power, reward tokens from the controllers, uncertainty about being in a simulation. | Reward tokens invite seizing the reward channel (wireheading). A balance of power fails once one agent dominates. All depend on the AI valuing the incentive. | **Differs.** Reward tokens are exactly the maximisation the axiom rejects ("tend, don't maximise"; the breath cycle). The axiom keeps the social idea but changes its role: other people are a source of the quality signal, not a deterrent. |
| **Stunting** | Limit cognitive capacity or access to information. | Too little and it escapes; too much and it's useless. It's hard to know which information is safe, since much can be inferred from little. | **Mostly silent.** The axiom's "enough" (domesticity, below) is a chosen limit on *wanting*, not an imposed limit on *ability*. |
| **Tripwires** | Tests that trigger shutdown on detecting a dangerous behaviour, ability or content, including honeypots. | A capable system may anticipate and avoid them (the treacherous turn). | **Complementary, and already in our method.** The pilot's quality stop is a tripwire. The probe of the gap between knowing and doing, and checking behaviour when watched vs unwatched, are candidate tripwires for akrasia and scheming. Cotra's schemer is the treacherous turn. |

## Motivation selection

| Method | What it is | Bostrom's main pitfalls | Axiom: builds on / differs |
|---|---|---|---|
| **Direct specification** | Write down the rules (Asimov) or the goal to optimise (for example hedonism). | Human values are too complex for that. Errors in the account *or its translation into code* are catastrophic (hedonium, smiley faces). | **The axiom avoids it at its core.** But the prompt's directives *are* direct specification, which is where the red-team breaks landed (rounds 1–2). Andrew's paired tensions are meant to keep that layer from hardening into rules. |
| **Domesticity** | Give modest, self-limiting goals (narrow scope, low impact). | "Modest" and "low impact" are hard to specify too, and can themselves be instantiated perversely. | **Partly adopted, reshaped.** The axiom's limits are *rhythmic*, not modest: tend, rest, enough; every phase of the breath cycle is needed. It's a pace, not a smaller goal. |
| **Indirect normativity** | Specify a *process* for working out values, such as what we would want on idealised reflection (developed in ch. 13 as CEV). | The process is still hard to specify, and getting it right is deferred, not avoided. | **The axiom's core.** "Better" is approached, never declared. **How it differs from CEV:** CEV extrapolates idealised human wishes, in effect computed once. The axiom is ongoing and relational: worked out inside each relationship, over time, at every timescale, and read from residue. It's a process lived in practice, not a computation run once. |
| **Augmentation** | Start from a system whose motivations are already acceptable (a human, or an emulation) and enhance its abilities. | Motivations may be corrupted as abilities grow. It isn't available for AI built from scratch. | **Close to the fine-tuning plan.** Start from Qwen, which *knows* evidence from pressure (the probe), and strengthen acting on it. Bostrom's corruption warning maps to the side effects we watch for: coldness rising, updating falling, and the judge being gamed. |

## The broad difference, for the write-up

- **Bostrom frames the problem as designers controlling an agent.** The axiom frames it as an agent in relationship:
  - quality is accessed *through* relationship;
  - integrity is shown to others, not certified alone;
  - absent parties are brought into the room.
- **This doesn't replace capability control.** Boxing, tripwires and oversight still matter, and the axiom accepts
  corrigibility on actions (see `alignment-approaches-as-benchmarks.md`). It changes what the motivation layer is
  aiming at.
- **The weakness to admit:** indirect normativity is the hardest method to translate into behaviour, and the pilot
  shows that gap (studies 3b/3c, and the probe). The axiom's bet is that training on examples and relationships
  crosses it better than rules do. That bet is still untested.
