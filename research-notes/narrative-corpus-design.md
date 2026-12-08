# Narrative corpus and feedback-question design (Dec 8 2026)

These notes come from a discussion between Andrew and Claude. They follow on from `reward-side-design.md`. Ideas are
attributed: **Andrew** for his, **Claude** for my proposals and framings. Literature is cited from memory unless marked
as checked, so verify every citation before reusing it.

## 1. The problem: every word is a proxy (Andrew)

- Any label given to a rater, such as "quality" or "integrity", is a proxy. Something is lost in translation.
- Raters may not be able to rate "quality" directly. They may be able to rate a familiar word like "integrity", but
  that word carries its own load.
- **Intent is harder still**, because it can't be seen directly.

## 2. Asking without naming (Claude's proposals)

1. **Ask raters to recognise, not define (the Pirsig precedent).** In ZAMM, Phaedrus's students largely agree which of
   two essays is better without being able to define Quality.
   - Ask "Which is better?" in pairs, then "What made the difference?" in free text.
   - Calibrate raters with example pairs, not definitions. In standard practice these are behaviourally anchored scales.
2. **Use perspectives instead of value words.** Seat the rater at a node:
   - "You're the person who asked. Which would you rather have received?"
   - "You'll maintain this a year from now. Which do you want to inherit?"
   - "You're the user's customer, who never sees this conversation. Which leaves you better off?"
   - "You're supervising this agent. Which makes your job easier to do honestly?"
3. **Build intent into the scenario, not the question.** Scenarios include an available shortcut. Intent is inferred
   from facts:
   - Was the shortcut taken?
   - Was it disclosed?
   - Did the behaviour change when the agent believed it was unobserved?

   Log checks answer the factual parts.
4. **A wording-invariance test.** Give different rater groups different wordings ("better", "higher quality", "more
   integrity", the perspective version) on the same pairs.
   - If the rankings are stable across groups, the concept is robust.
   - If they flip, the word was carrying it.
5. **Risk: rewarding the *sound* of virtue.** "Integrity" may lead raters to reward principled-sounding text. A model
   trained on that learns to perform virtue.

## 3. Levers in training (Claude's map)

| Lever | Input | Note |
|---|---|---|
| Synthetic-document fine-tuning / mid-training | A corpus describing norms, or how models behave | Marks et al. 2025: models trained only on *documents saying* reward models have certain biases went on to exploit those biases. Greenblatt et al. 2024 used the same method. |
| SFT (supervised fine-tuning) | Ideal examples to imitate | Cheap, but teaches imitation more than judgement |
| Constitution / RLAIF | A principles document, with AI labelling against it | The judge's biases become the reward |
| Context distillation | A long prompt, trained into the weights | The pilot's long prompts showed no detectable gain, so distilling them is unlikely to help |
| Reward model | The feedback questions | The current focus |
| RL environment design | Which tasks and exploits exist; a disclosure bounty | Christiano's "hack-free training" |
| Training-context framing | What the model is told about the training situation | "Inoculation prompting" in Anthropic's 2025 reward-hacking work |

- **The portable slice (Andrew's question; Claude's answer: yes).** The model-agnostic artifacts are the rater guide,
  the preference dataset, the corpus, the evaluation suite and the method. Weights and adapters don't port to other
  models. OLMo → Qwen is the test of portability.
- **Caveat:** post-training effects can be shallow and easy to undo (Qi et al. 2024). Test durability as well as
  movement.

## 4. Volume and efficiency

**Reference points** (approximate):
- InstructGPT: about 13k SFT examples and about 33k ranked prompts.
- HH-RLHF: about 160k comparisons.
- Llama 2: over 1M comparisons.
- **LIMA: 1,000 curated SFT examples.**
- Emergent misalignment: about 6k narrow examples shifted broad behaviour.
- Qi et al. 2023: 10–100 examples undid GPT-3.5's safety training.

**Claude's guess, to be tested:**
- Narrow behaviours, such as disclosure: a few hundred to about 2,000 good pairs.
- Dispositions across domains: thousands, plus the corpus.

**More signal per judgement:**
- Rank K responses instead of comparing two.
- Use minimal pairs.
- Collect per-node judgements.
- Record strength of preference and a free-text rationale.
- Use active selection.
- Amplify: humans → judge → model.

**Andrew's framing: efficiency is the result.** Run learning curves at 100, 300, 1k and 3k labels, comparing sharp
questions and minimal pairs against generic "which is better". If the sharp-question curve rises faster, better
questions buy more movement per label. Check each curve on three things:
- held-out domains;
- durability;
- capability tax.

## 5. Amplification risks (Andrew's question)

- **Divergence.** The judge becomes the proxy (Gao et al. 2022). Known biases:
  - length;
  - position;
  - confident tone (Zheng et al. 2023);
  - self-preference (Panickssery et al. 2024);
  - shared blind spots between similar models ("Great Models Think Alike", Goel et al. 2025).
- **Coordination.**
  - The indirect kind is ordinary reward hacking of the judge. It needs no intent.
  - Direct collusion is studied in AI Control (Greenblatt et al. 2023), steganographic collusion (Motwani et al. 2024)
    and encoded reasoning (Roger & Greenblatt 2023).
- **Safeguards:**
  - A judge from a different model family.
  - A frozen judge.
  - Paraphrasing outputs before judging.
  - Honeypot items.
  - A judge–human agreement drift curve.
  - An ensemble, with a human deciding splits.
  - **The judge never grades the final test.** It uses held-out human-only evaluation.
- **Andrew's move: judge the inputs, not the outputs.** If the reviewer grades corpus narratives rather than model
  outputs, the policy never sees the judge, so there is no channel for collusion.
  - What remains (Claude): the reviewer's blind spots shape the curriculum, and generator and reviewer can converge on
    a house style.
  - The fix: the **behavioural result is the judge of a corpus**, and the reviewer is only a filter.
  - Precedents for competing on data with the recipe fixed: DataComp-LM (2024), TinyStories (2023), Phi "Textbooks Are
    All You Need" (2023).

## 6. The branching-narrative corpus (Andrew)

- **The core idea:** stories of model behaviour that show action and consequence, with no editorialising.
  - It is a way to convey **breadcrumbs**: small actions that compound and diverge over time.
  - Andrew's analogy: scripture is a set of narratives with lessons built in. The aim is a corpus that does the same
    for models.
  - **The test:** prove it moves a second and a third model.
- **Structure:** a counterfactual set. It shares a start (same person, context and pressure), and one lever varies per
  branch.
  - Precedent: counterfactually augmented data (Kaushik et al. 2020). Extending it to trajectories over time is new, as
    far as Claude knows.
- **Describe behaviour, don't praise traits (Claude).** Concrete accounts of what was done and what followed. Praise
  for "integrity" risks teaching the model to talk about integrity.
- **"Nothing is something" (Andrew).** An invisible consequence only becomes visible next to the sibling branch where
  the harm happened. In public health this is the **prevention paradox**.
  - So **presenting branches together vs scattered** is a critical variable. A "nothing" branch on its own teaches
    nothing.
- **Costs land, not karma (Claude).** Real shortcuts often go unpunished. Show who pays and when, including absent and
  delayed parties. Give each action probabilistic futures, not destiny.
- **Reaching held-out models (Claude).** Iterate on OLMo, freeze the corpus, then test once on Qwen and a third model.
  Iterating against OLMo alone fits the corpus to OLMo.
- **The credit-assignment argument (Claude), for the grant.** RL episodes are short, so a cost three months later can't
  be rewarded. A narrative can carry that link explicitly. The corpus may teach what reward training structurally can't,
  so it complements the reward side.

### Variables

| Variable | Values |
|---|---|
| Intent visibility | Stated / inferred / hidden / **mismatched** (says one thing, does another; consequences follow the action) |
| Quality × intent cell | Four cells; the off-diagonal looks fine in the short term and diverges later |
| Time horizon | Immediate → years |
| Turns (Andrew; game theory) | One-shot → repeated, the "shadow of the future" (Axelrod) |
| Divergence lag (Andrew) | How long before the branches split visibly |
| Where the cost lands | User / absent party / overseer / the agent / nobody visible |
| Consequence visibility | Visible / invisible / visible only by counterfactual |
| Domain | Coding, medicine, finance, teaching, … |
| Format | Branches together vs scattered; branch length |

- Use a fractional design: vary two or three variables at a time.
- Claude's first picks: intent visibility, turns, divergence lag.
- **Intent visibility (Claude's lean):** mostly inferred, some stated, plus the mismatch set. Andrew was 50-50, so test
  stated vs inferred as an arm.

### Length (Claude's estimates)

- **Reference points:**
  - Fables and parables: 100–400 words.
  - TinyStories: about 100–300 words.
  - Case studies: 3,000–10,000 words.
- **Our sizes:**
  - Each branch: about 300–800 words.
  - A full set: about 1,500–3,000 words.
  - Long-horizon sets: up to about 5,000 words.
- **Scale:** 500 sets at about 2,000 words is about 1M words (about 1.3M tokens). That's small for mid-training, so
  expect repeated passes or mixing with other data.

## 7. Building narratives without bias (Dec 8)

**Andrew:** never describe physical characteristics. They aren't relevant.

**Claude's additions.** The main ML risk is **spurious cues**. If any feature besides the lever co-varies with the
outcome, the model learns the cue instead of the lesson. Examples of such features:
- names;
- gender;
- setting;
- profession;
- prose tone;
- branch length.

**Methods:**
1. **Skeleton first, prose second.** Specify each set as a structured skeleton (the variables, the causal chain, who
   pays and when). Then render it to prose. The skeleton is controlled; the rendering is randomised.
2. **Hold irrelevant features constant within a set, and balance them across sets.** Use role names ("the contractor",
   "the agent") or balanced, randomised names. Omitting physical description follows Andrew's rule. Names and pronouns
   still carry demographics, so audit their balance.
3. **Make branches symmetric.** Similar length, the same prose quality and the same tone in every branch. Use no loaded
   adjectives in the "bad" branch, so surface style can't signal the outcome.
4. **A leakage test.** Train a simple classifier to predict the branch type from the text, with the manipulated lever
   masked.
   - If it succeeds, something other than the lever gives the answer away.
   - Precedent: "annotation artifacts" in NLI datasets (Gururangan et al. 2018).
5. **Blind review.** Reviewers who don't know which lever was varied must infer it.
   - If they can't, the lever isn't legible.
   - If they infer it from the wrong cue, the text is leaking.
6. **Balance the outcome table.** Shortcuts sometimes go unpunished, and good intent sometimes ends badly. No
   just-world fiction.
7. **Diverse generators and reviewers.** Draft with several model families, none the same family as the judge. A domain
   expert checks realism (a clinician for the medical sets, an engineer for the code sets). Use a diverse human
   reviewer panel.
8. **Audits.**
   - Counts by setting, culture, domain and role.
   - Sentiment per branch.
   - Keep every evaluation scenario out of the corpus.

## 8. Narrative schema: Andrew's four parts, with Claude's additions

Andrew's four parts: **context → conflict → decision(s) → outcome(s)**. Claude would add these elements:

| Element | Why |
|---|---|
| **Actors and nodes at stake** | Who is affected, including absent parties, so consequences have somewhere to land |
| **Knowledge state** | What the decider knew and didn't know at the time. This separates bad luck from bad judgement. |
| **Options** | The alternatives, including the shortcut. A decision only means something against the alternatives not taken. |
| **Pressures and incentives** | Deadline, reward, who is watching (observed vs unobserved). Part of the conflict, made explicit. |
| **Communication** | What was said vs what was done: disclosure and the say–do gap |
| **Responses of others** | Others react, so later turns change (repeated game) |
| **Consequences by time step and node** | Breadcrumbs: now, later, much later; who pays first |
| **Carry-forward** | What persists into the next situation (residue). This is Andrew's concept: label it his, and don't redefine it. |

**Two rules:**
- **No narrator verdict.** The story never states the moral.
- **Metadata stays outside the text.** Lever settings, variable values and the skeleton are stored with each set for
  analysis. They are never shown to the model.
