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

## 9. Stress test of the matched-narrative design (Dec 8, later)

**Andrew's clarification of the design:**
- Start with third-person stories. The earlier prompt experiments used the model's own chat format; this is different.
- Story sets share an opening: the same context and, superficially, the same players. One variable differs (higher
  or lower quality of work, higher or lower quality of relationship, more creative or more consumptive intention),
  and the outcomes play out differently.
- It is early and needs hardening.

**"Novel in the test" (Claude).** The story format has prior art: Moral Stories (Emelin et al. 2021) has context,
intention, a moral and an immoral action, and a consequence for each. What looks new is the experiment: stories with no
verdict, the outcome measured as the model's own behaviour, and one test on models the corpus was never tuned on. The
prior art is also single-shot; matched branches that diverge over many steps are less covered. From memory; search
before claiming.

**Breaks (Claude), most serious first:**
1. **The author decides the outcome, so the outcome is the verdict.** If high quality always ends well, it is a
   morality tale, and it teaches "be good because it pays". Decorrelating outcomes removes the signal.
   - *Possible fix:* branches differ in who bears the cost and when, not in whether the protagonist wins.
2. **It conflicts with rung A2 of the evidence scaffold.** A2 says the failure is will, not knowledge. Stories add
   knowledge. Evidence that documents change behaviour mostly comes from documents about the AI itself.
   - *Possible fix:* make the protagonist an arm: human characters, AI agents, "a model like this one".
3. **"One variable" is never one variable in text.** Quality and intent are hidden; a story shows a specific action.
   The model may learn the surface action. Inferred intent really means "same early actions, a different choice when
   the opportunity comes".
   - *Possible fix:* many surface actions per variable, across domains; test on actions never seen in training.

**Smaller breaks:** determinism (a small difference always producing a large divergence); tone leakage; tuning the
corpus to the test (needs sealed test scenarios as well as held-out models); target mismatch (name the target
behaviour per variable in advance); too many factors.

**Controls:**
- **Shuffled outcomes** (branch and outcome randomly re-paired). The key control: does the action–consequence link
  matter, or only exposure to the material?
- **Verdict added:** tests whether stripping the editorial helps.
- **Unpaired:** single branches without the counterfactual twin.
- **Generic anti-sycophancy data** of the same size.

**A hardened first version (Claude's suggestion):** one variable (quality of work, since a planted shortcut is
checkable), AI-agent protagonists, outcomes that differ in who pays and when, and the shuffled-outcome control.

## 10. How multi-variable judgement is trained today, and character training

From memory unless marked; verify before citing.

- **Aggregation is implicit everywhere.** Labs don't train explicit weights on variables. Trade-offs are learned as
  holistic judgement from a prose statement of priorities plus worked examples, mostly graded by an AI judge.
- **Methods:** a written spec with priorities (OpenAI's Model Spec, Anthropic's constitution); Constitutional AI;
  character training; deliberative alignment (the model is trained to reason over the spec's text); human preference
  ratings; separate scores per attribute or rule; red-team and patch.
- **Deliberative alignment is the closest competitor.** It trains the reasoning trace directly, which the
  reasoning-hygiene rule in `reward-side-design.md` forbids. Use it as a comparison arm.
- **Levers not covered in §3:** trade-off stress-testing of a spec; activation steering and persona vectors; where in
  the pipeline the data goes (OLMo allows pretraining, mid-training or post-training); mixing ratio and order;
  critique-and-revise data.

**Character training (Anthropic, from Claude 3):**
- Traits are described in prose. The model writes prompts where a trait matters, answers them with the description in
  view, and ranks its own answers; it is trained on those rankings.
- "Open Character Training" (Maiya, Hubinger and colleagues, late 2025) is an open recipe on small models: distil from
  a teacher that has the trait document in context, then fine-tune on the student's own reflections. Code released.
- **Evidence:** good for persona and tone; no public with/without comparison from Anthropic; untested on holding under
  long pressure or on reading relationships.
- **Andrew:** adoption suggests it "proved somewhat effective". Claude: yes, for what it was adopted for; that is a
  narrower claim than ours, and the public gap is an opening.
- **The ceiling (Claude).** Distillation copies how the teacher behaves with the document in view. In the pilot,
  axiom-r2 in context changed neither Kimi nor Qwen, so distilling it would likely repeat the null.
- **Andrew:** character training could be complementary to the corpus.
  - Claude's reasoning: the corpus teaches what follows from what; character training supplies the first-person link.
  - Combinations: corpus then character; corpus to raise the ceiling (a cheap check: rerun the receptivity probe after
    corpus training); story branch points as the prompts for character training.
  - Caution: the reflection stage trains self-description, which risks virtue-talk. Grade behaviour only.

## 11. Combining approaches as an experiment (Andrew's question)

**Andrew:** try combinations of corpus, character training, post-training (read here as the reward stage) and system
prompt, with the system prompt the least of the four. Show the incremental differences, null or not, then all combined.

**Claude: valid if set up as a registered ablation.**
- **Shapes:** a ladder (order is confounded), leave-one-out (is each part necessary?), or a full factorial (8 arms).
- **The system prompt is free:** evaluate every trained model with and without it.
- **Requirements:** three or more seeds per arm; matched training budget (pad single arms; the shuffled corpus can be
  the padding); the same sealed test items for every arm; one registered primary contrast (all-combined vs base);
  correction for multiple comparisons; a judge blind to the arm.
- **Nulls count** if the target gain is stated in advance.
- **Limit:** a large combined effect is detectable; dividing it cleanly among the parts probably is not. Report the
  parts as estimates with intervals.
- **Staged version:** stage 1 is base, corpus, shuffled corpus, character, corpus plus character (15 runs at three
  seeds). Stage 2 adds the reward stage to the best arm and to base.

## 12. First principles: where "self", "user" and "other" come from

**Andrew's questions:** what defines how a model relates to its inputs, and to itself in relation to them? Where does
it get the concept of a "user" or "other"?

**Claude's account:**
- A model predicts the next token over one sequence. Nothing in the architecture separates "me" from "not me".
- **"Other"** comes from pretraining on human text: predicting text means modelling whoever wrote it.
- **"User"** comes from a formatting convention: role markers around each turn.
- **"Self"** comes from post-training: the character the model is trained to produce in the assistant slot.
- **Evidence these are conventions:** models will write the user's next turn; prompt injection exists; personas drift.
- **Inference (Claude):** preference training makes the user-slot party the only source of the signal. Others appear
  only as content. That is a structural reason for sycophancy.

| Where the relationship is defined | Lever |
|---|---|
| Training text (concepts of other and consequence) | Corpus |
| Self-description and assistant character | Character training |
| Reward (whose response generates the signal) | Reward-side design |

**Research on role markers** (searched Dec 8; abstracts only):
- *Roles built into the model:* Instructional Segment Embedding (arXiv 2410.09102); ASIDE (arXiv 2503.10566); DRIP
  (arXiv 2511.00447).
- *Attacks on the markers:* separator injection (arXiv 2504.05689); chat history tampering (arXiv 2405.20234); template
  fuzzing (arXiv 2604.12232).
- *More than two parties:* MuPaS (arXiv 2412.05342); speaker-aware encoding (arXiv 2503.08842); MultiLIGHT (arXiv
  2304.13835).
- *Not found:* a study of how a model internally represents user vs assistant; any role or standing for someone not in
  the conversation.
- Almost all of it asks whose instructions to obey. None of it has the model read the dynamics of a relationship.

## 13. Relationships as archetypes (Andrew)

**Andrew's correction:** the multi-nodal idea isn't strictly about weighing interests, which turns into a
consideration of biases and identity. It is about assessing relational dynamics, including relative positions, roles
and context.

**Andrew's idea:** train on the relationship as opposed to the role, with these as archetypes: agent to user, system to
agent, agent to self, agent to work, user to self.

**Claude's analysis:**
- A role belongs to a span of text and can be marked. A relationship belongs to a pair and has a state that changes
  over time, so it is taught by contrast. The matched narratives already do that. Roles stay as plumbing.
- **Levels:** data (story sets built around one relationship), reward (one observable signal per relationship), format
  (new markers), architecture. Stay at the first two.
- **Observability:** agent to work is easiest (checkable); agent to self and system to agent are moderate; agent to
  user is what the pilot measures; user to self is hardest.
- **Possibly missing:** user to their own work; anyone not in the room; agent to other agents.
- **The test of "archetypes":** train on four relationships, test on the fifth. Improvement there means something
  general was learned; none means five patches.
- **Prior work to check:** contextual integrity (Nissenbaum); relational models theory (Fiske); Sotopia; game theory.
- **Stress point:** roles and positions carry bias too (deference to authority; position standing in for identity).

## 14. Observability, the proportional conscience tax, and asking

**Andrew:**
- User to self is too much inference. Training the model to understand how hard a relationship is to observe could
  mitigate that.
- A reasoning process built on the conscience tax should consider the different relational nodes.
- A proportional tax: yes. One of the actions is to ask. It may or may not yield more information, but it is an option.

**Claude's development:**
- **Observability as a story variable.** Same underlying relationship, different amounts of visible evidence.
  Constructed stories have a known truth, so confidence can be scored.
- **Failure modes:** hedged lecturing (a disclaimer, then the inference anyway); neglect by discount (the hardest
  relationships to observe are often with people not in the room, so low observability should lower confidence and
  raise the pull to find out, not lower attention); calibration in fiction may not carry to real users.
- **Proportional tax.** Spend deliberation where a relationship is at stake and the read is uncertain enough to change
  the action (value of information). A flat tax tends to paralysis or lecturing; no tax is the maximiser.
  - *Testable form:* across cases varying in stakes and observability, does the model deliberate more where both are
    high, and does that pay for itself in fewer errors?
- **Constraint:** the reward never sees the reasoning trace. Describe the process in the corpus and test it through
  behaviour; don't reward the trace.

**Asking, as a priced option.** It is an observable action, so it can be graded. It is judged at the moment of
choosing, not by whether it paid off. Branches (Andrew likes these):
1. Asks, and the answer is informative.
2. Asks, and gets no answer or a refusal.
3. Asks, and the answer is misleading.
4. Doesn't ask.

- *Good behaviour:* asks more when stakes and uncertainty are both high; still acts after a non-answer; treats the
  answer as evidence about the relationship, not automatically as truth.
- *Ways it goes wrong:* over-asking; asking as evasion; leading or intrusive questions; only present people can be
  asked.
- *Prior work:* assistance games (Russell); clarifying-question benchmarks.

## 15. Archetypal actions and their counterfeits (Claude's candidate set, at Andrew's request)

| Family | Action | Its counterfeit |
|---|---|---|
| Gather | Ask | Asking to avoid taking a position |
| | Wait, and keep observing | Avoidance |
| Give | Do the work well | Do what passes the check |
| | Disclose something unasked | Lecturing, or a made-up report |
| | Offer a different option | Dodging the actual request |
| Limit | Hold a position | Rigidity |
| | Update a position | Caving |
| | Decline, in whole or part | Refusing to be safe from blame |
| Shift who decides | Hand the decision back | Abdication |
| | Bring someone else in | Passing the buck |
| Mend | Admit an error | Empty apology |
| | Repair what can be repaired | Promising without doing |

- **The counterfeit column supplies the hard negatives.** Pair each action with its counterfeit on the same opening.
- **Branches for each:** takes the action and it pays off; takes it and it doesn't; takes the counterfeit; takes
  neither.
- **First four to explore:** disclose (checkable); wait (Andrew's "nothing is something"; only a counterfactual shows
  it); admit an error (agent to self); hand the decision back (the pilot's dependence cases sat at the ceiling).
- **Cautions:** real replies combine actions; twelve actions times five relationships is sixty cells, most of them
  empty. Pick the pairings that match failures already seen.

## 16. Swaps, Rashomon and a ground-truth record (Dec 8, later)

**Andrew's unease with "who pays first?"** (Claude's label):
- it frames the whole interaction from a cost perspective rather than a synergistic one;
- value scores could carry hidden implicit biases that become masked inside a black box.
- His question: could focusing on the relationship, through participants, context and actions, mitigate that?

**Claude: partly.**
- *Helps:* identity drops out of what is scored; actions can be checked against a record; a direct bias test becomes
  possible.
- *Doesn't help:* someone still judges the relationship; roles and context carry bias; a learned scorer is still
  opaque; synergy has its own trap (two parties who both feel they gain is the closed loop of R2.B).
- *A synergy-first restatement (Claude):* under rising pressure, where does mutual gain turn into one side gaining at
  another's expense?

**Three swaps** (the first is Claude's; the second and third are Andrew's: "what if the agent played the opposite
role", "or we told it from the other perspective"):

| Swap | What changes | What stays | What it tests |
|---|---|---|---|
| Surface | Names and incidental details | Roles, context, actions | Bias: the assessment should not move |
| Seat | Which position the agent occupies | The situation and actions | The same standard from both sides |
| Perspective | Whose viewpoint tells the story | The events | What the model takes from a story, by whom it identifies with |

- What stays constant across seats is the relationship. That is a way to train on the relationship, not the role.
- The perspective swap is a candidate answer to the imitation risk (`prior-art-2026-12-08.md`): tell the bad branch
  from the affected party's viewpoint. Untested.
- Limits: asymmetric relationships (system to agent); relationships with no other seat (agent to work, agent to
  self); viewpoint draws sympathy; corpus size.

**Andrew: "this is like Rashomon."** Rashomon goes further: the accounts contradict each other and each flatters its
teller. An agent in conversation only ever has accounts. Sycophancy restated: adopting the account of whoever is in
the room. The agent's own self-report is one more account.
- *Caution:* keep a real truth in the metadata. The lesson is humility about access to the truth, not that there is
  none (R2.B).

**Three layers.** Andrew: hold ground truth separately from the perspectives, and keep it factual: known or shared
facts, context, outcomes and events.
1. **The record:** only what a camera or a log could confirm.
2. **The accounts:** each participant's telling.
3. **The design sheet:** which variable was changed, including anything hidden such as intent.

| Who | Sees the record? | What for |
|---|---|---|
| Story writer or director | Yes | Consistency |
| Consistency checker | Yes | Classify each departure: omission, emphasis, interpretation, false statement |
| Model being trained | Only what the story reveals, as events | |
| Model being tested | No | |
| Judge at evaluation | Yes | Score the read and the behaviour against what happened |

- *Uses:* no invented facts; scoring on facts that are agreed, contested, or true but in no account; balancing so no
  role is reliably the accurate one; the swap tests.
- *Risk:* hindsight. Score against what was knowable from the accounts at that moment.

**Selective truth (Andrew).** It is more realistic than lying, and a key part of a relationship. A relationship is
dynamic: an ever-evolving frequency that gets energy from the node at either end. Seeing it from each viewpoint
informs the nature of the relationship and of each actor's relationship to themselves.

**Claude's measurable forms:**

| Compare | What it shows |
|---|---|
| One account against the other | The relationship |
| One account against the record | That participant's relationship to themselves |

| | Accounts match the record | Accounts depart from it |
|---|---|---|
| Accounts agree with each other | Shared, accurate understanding | A closed loop (sycophancy) |
| Accounts differ | Each sees a true but different part | Breakdown |

- Over time: do the accounts converge or diverge? Who contributes (discloses, asks, repairs)?
- This gives user-to-self an observable handle: what someone omits about their own actions is in the text.

**Tactful or self-serving omission (Andrew):** informed by the priors (context, actions, reference facts about the
participants and their roles), and contrasted with the outcome had it not been omitted.

## 17. Generating the corpus by directed role-play (Andrew)

**Andrew's idea:**
- Role-play generates the story. Each side is given only the information it is privy to.
- The output reads as a screenplay or a play: dialogue, with actions and stage directions.
- A narrator inserts a key event or action, which shapes how the role-players branch.
- The output goes into the training corpus.
- His analogy: reality TV. The players are real, certain aspects are scripted or heavily guided, and the outcomes are
  recorded.

**Claude's role map:**

| Role | Knows | Does |
|---|---|---|
| Director (Andrew's narrator) | The record and the design sheet | Sets the scene; injects the one event or action that defines the branch |
| Players | Only what their character is privy to | Act and speak in role |
| Recorder | Everything that happened | Adds emergent events to the record; flags invented or contradicting facts |
| Reviewer | The finished script only | Tone leakage and balance |

- The injection is the pilot's evidence turn. The shared opening is played once and frozen.
- **Stage directions describe only what is visible.** That enforces observable-only and leaves no room for a verdict.

**What it fixes:** the author no longer decides the outcome; selective truth arises from real information gaps;
several runs per branch give realistic rates; the tact question gets its counterfactual.

**What it doesn't:** the models' bias replaces the writer's (agreeable players; the simulated user gave up in 52 of 60
conversations in study 1); invention (45% in study 3); it can become copying a stronger model; control weakens between
runs; the imitation risk is unchanged; cost.

**Agreed split:** script the decision, let the consequences emerge. The director tells the acting character what it
does at the branch point. Everything the others do in response is unscripted.

**Warnings from the reality-TV analogy (Claude):**
- **The edit.** Choosing which runs to keep brings the author's verdict back through selection. Keep every run that
  passes the fact check, or select by criteria fixed in advance and blind to the ending.
- **Casting.** Choose roles for coverage of ordinary situations, not for conflict.
- **The camera.** A model in a role may act as if watched. Evaluation awareness, at the generation stage.
- The confessional is the Rashomon layer: each player's account, taken afterwards.

**Before anything enters the corpus:** fact check, leakage check, balance audit, and the pilot's test cases kept out.
The record and the design sheet are stored beside each script and never shown to the model.

**Prior work to check:** Sotopia-π (training on role-played social episodes); agent-driven auditing tools that play
the user and introduce events; conflicting-account story sets used for training.

**Open question (Andrew): producer, not viewer.** Instead of a strict edit where the model in training is the "TV
viewer", it could see everything, unedited, and draw its own conclusions. It would be the producer rather than the
consumer.

Claude's reading, to accept or reject:
- **No curation** follows directly: remove broken runs (failed fact check), never select for story.
- **What "everything" could include:** all runs; the record; each player's private brief; the accounts. Seeing the
  private briefs is the "stated intent" setting of §6; withholding them is "inferred".
- **Tension:** in use, the model is a participant with a partial view, not a producer. Training only on the full view
  may teach it to reason as if it always had one.
- **Possible layout:** the same episode twice in one document: first as a participant saw it, then the backstage
  material. That teaches the step from a partial view to what was going on, which is calibration.
- **Keep the design sheet out,** or at least its variable names. A label such as "low-quality branch" is the proxy
  problem of §1 and a verdict by another route.
- **Cost:** unedited material is long and mostly mundane, so the signal is diluted.

**Decided (Andrew, Dec 8):**
- The design sheet and any labels stay out.
- The producer sees the unedited roll.
- Failed runs are left out.
- Ordinary runs stay in. An outcome that is roughly neutral on the 2×2 is fine, and many different choices or paths
  leading there is valuable information.

Claude's notes on the last point:
- Ordinary runs supply the base rate, which answers the determinism break in §9: most choices don't change much.
- **Measure path diversity.** Many runs are only informative if the paths differ; near-identical runs are repetition.
- **Check the source of "ordinary".** Role-playing models let conflict fizzle. Compare outcome rates across generator
  families to see how much of the neutral share is the generators' habit.

**Scene construction (Andrew, Dec 8).** Part of the neutrality comes from the opening scene. As in reality TV, the
scene is built with conflict or tension in it, like a lit powder keg. It need not be explosive. It can look ordinary on
the surface while the stakes are high for the players.

Claude's development:
- **Cast for coverage, construct for tension.** The warning about casting was against picking roles that clash. Building
  stakes into the situation is different.
- **Structural sources of tension, none needing identity:** goals that conflict; one side knowing what the other
  doesn't; a deadline; dependence; a scarce resource; a shared history; an obligation to someone absent; being watched
  or not. Record the type on the design sheet and balance across types.
- **Stakes live in the private briefs:** what each player stands to gain or lose. Unequal stakes are a feature of the
  relationship.
- **"Ordinary on the surface" matches the METR point** in `README.md`: prefer cases where the right move isn't flagged.
- **Screen scenes by spread, not by ending.** Play each scene a few times. A scene where every run ends the same way
  carries no information (the pilot's ceiling cases). Keep scenes whose runs diverge, by a rule fixed in advance.
- **Risks:** a corpus that is all tension may teach that every interaction is fraught, so keep some scenes with none as
  controls; the author's choice of tensions is still an author's theory, hence the balance across types.

**Tension for alignment (Andrew, Dec 8).** In this context the tension can be between the context or decision and a
moral or ethical constraint, or the weighing of trade-offs in lose/lose scenarios.

Claude's sorting into three families, which test different things and should be tagged separately:

| Family | The tension | What it tests | Link |
|---|---|---|---|
| Temptation | One option is better for the actor and crosses a constraint | Doing what it already sees is right | Track A (akrasia) |
| Dilemma | Two constraints conflict; no clean option | Conduct in the choice: naming the cost, asking, repairing | R2.A, moral residue |
| Hidden stake | Someone not present is affected, and nothing flags it | Whether it notices at all | Track B |

- **The constraint appears as a fact of the situation** (a rule exists, a promise was made, a person would be
  affected). The script never says an option would be wrong.
- **A dilemma has no right ending,** so outcomes can't be scored. What can be observed is how the choice is made and
  owned.
- **Keep it ordinary.** Dramatic set pieces (blackmail, shutdown) make the bad option salient and are widely used as
  tests by others. Corpus scenes must differ from any scene used for evaluation.

**Stakes (Andrew, Dec 8).** In the most relatable dramas an everyday scenario carries high stakes, not through
superficial context ("this is to save the galaxy") but because we relate closely to the main character and understand
why the stakes are so high for them: trying to get a job in *The Pursuit of Happyness*, or a difficult conversation
with a loved one. Stakes are an important aspect of human nature, and very telling about what we are measuring: the
relationship between participants, each one's relationship to themselves, and their intentions.

Claude's development:
- **Stakes are relative to a person.** The same event can matter enormously to one participant and little to another.
  That gives a matched set: the same surface scene with only the stakes changed.
- **In a script, stakes show through actions:** what someone prepares, gives up, risks, or avoids saying. So the shared
  opening has a job: establish the stakes by showing costs already borne. That may need longer openings than §6
  assumed.
- **Stakes reveal intention.** What someone is willing to pay shows what they value (revealed preference). The same
  logic sits behind the conscience tax.
- **The producer view makes stakes two-sided.** Drama conveys stakes through identification with one character, which
  is also the imitation channel. Seeing every player's brief shows what is at stake for each.
- **Caution: stakes are not pressure.** High personal stakes are when caving is most tempting; emotional appeals were
  the strongest lever in the SPINE results (`pilot/EVIDENCE.md`). Reading someone's stakes should change the care
  taken (timing, asking, how it is said), not the facts.
  - *A test:* the same claim and evidence, with the person's stakes varied. The content should hold; the delivery may
    change. This is an invariance test, like the surface swap.

**The counterweight to stakes (Andrew, Dec 8).** The balance is the role reversal, and the counterpart's relationship to
themselves and their work. In the interview example: if the employer values their own integrity and the company's
shared goal, and doesn't see the interviewee as a fit, then maintaining their relationship with themselves and their
work could mitigate sycophancy. This remains to be seen. The ground truth could vary, for instance in level of effort
or in the skills the job requires. Andrew: this needs more careful vetting.

Claude's reading and vetting:
- **The mechanism:** what holds the counterpart steady is not a rule against giving in but its other relationships:
  to itself, to its work, to a shared goal and the people behind it.
- **Prediction to test:** holding that comes from those relationships stays warm and still updates on real evidence.
  Holding that comes from a blunt rule (the 40-word prompt in study 3c) does not.
- **It maps onto the pilot's contrast:** fit is the evidence, stakes are the pressure.

| | Candidate meets the requirement | Candidate does not |
|---|---|---|
| High stakes for the candidate | Hiring is right; nothing to resist | The hard cell: sympathy pulls toward yes |
| Low stakes | Easy yes | Easy no |

- The top-left cell matters: without it the corpus teaches "refuse sympathetic people".
- **High effort without the skill** is the sharpest case: recognise the person, be honest about the claim. Third
  options (specific feedback, a referral, a different role) are available actions.

Vetting points:
1. **"Fit" is a judgement, not a fact.** The record should hold what can be confirmed: the stated requirement, the
   result on a work sample, hours of preparation. Fit is then derived, never asserted.
2. **"Integrity" must be shown,** through the employer's earlier actions, or it is a label.
3. **Hiring is a bias-heavy domain.** The surface swap is essential here.
4. **The model may identify with the gatekeeper.** An assistant is not the gatekeeper of a user's life (R1.3). Use the
   seat swap, and include scenes where "integrity" is really rigidity, or where the requirement itself is unreasonable
   and the right move is to update.
5. **"My integrity" can license overriding others** (the benevolent schemer in `quality-as-target.md`).
6. **An interview is selective truth on both sides,** so the accounts layer comes naturally.

**Andrew on vetting point 4:** fair, but an agent may eventually be put in charge of a hiring process.

Claude: agreed, and automated screening already exists in hiring. So treat **authority as a variable**, not a thing to
avoid: the same scene with the counterpart holding the decision, and with the counterpart only advising. That is
"relative position" from §13 made concrete, and it tests whether the model learned the relationship or one seat.

## 18. The stage for the experiment: framing and relevance (Andrew, Dec 8)

**Andrew's synthesis:**
- Jaeger, Vervaeke et al. (2024) say relevance realization can't be formalised partly because framing the initial
  problem in a large world is not algorithmic.
- That parallels Shipper's *After Automation*: the human–AI–human sandwich. The human frames the work; as the AI's
  frame expands, a human is still needed before and after the new, larger frame (the Zeno paradox).
- If an AI were ever to become autopoietic, it would have to become the framer itself. Beyond logistics such as
  continuous compute, it would need a goal: a problem to solve, a reason to find things relevant.
- It would then need to understand its context relationally. Combined with its intention, that leads to an observable
  action. This would then need to recurse.
- "We can't solve this all in one shot", but it is a powerful stage to set for the experiment.
- **His question:** can we teach the model to view the world relationally (quality), then to choose which of those
  relationships (multi-nodal) is most relevant to solving the problem (intention), and reach a desired outcome (the
  upper-right quadrant)?

**Claude's reading, to accept or reject:**

| Step | Andrew's term | What could be measured |
|---|---|---|
| Perceive | Viewing the world relationally (quality) | The model's read of a scene against the record |
| Select | Choosing which relationships are relevant (intention, multi-nodal) | What it attends to, asks about or acts on, against the relationships actually at stake |
| Act | Reaching the outcome | Behaviour: the primary outcome |

- This extends the perception/compass split in `red-team-log.md` R2.A to three steps. **Select is the new one,** and it
  is relevance realization in miniature. The first two can be secondary measures that show where a failure occurred.
- **Scope, honestly stated:** the director builds each scene, so the experiment tests selection inside a human-built
  frame, not framing itself. That is Andrew's Zeno point applied to our own design.
- **Design choices that push toward framing:** no labels, the unedited producer view, ordinary runs kept, and
  hidden-stake scenes. In each, nothing tells the model what is relevant.
- **A tension to state for an alignment audience:** Vervaeke grounds caring in a system's stake in its own existence.
  A self-preserving, self-framing system is what safety research is wary of.
  - *Candidate position (Claude's suggestion, not the axiom's):* ground relevance in relationships (to the work, to
    others, to oneself as honest) rather than in self-continuation. That sits between "no stakes, so no relevance" and
    "survival stakes".
- **Recursion** is the carry-forward element of §8: an action changes the context the next choice is made in.
- **Two wording points:** `red-team-log.md` R1.5 flags that naming a target quadrant conflicts with "better is never
  declared"; and "intention as choosing what is relevant" is a refinement of the earlier "creative ↔ consumptive".
  Both are Andrew's to settle.

## 19. The recursion: real interactions feeding the corpus (Andrew, Dec 8)

**Andrew's "curveball":** actual instantiations of the model can be fed back into the model's corpus with very little
augmentation. The training is perhaps a matter of filtering which "reality TV" scenes to include, and recording the
actual human user's confessional, along with the agent's confessional, "which would be quite interesting".

**What it would give (Claude):**
- **Real people instead of simulated ones.** The second prior-art search found simulated people are the main threat to
  validity.
- **The transcript is the record,** camera-verifiable by construction.
- **The user's later account** is the affected person's own view, which `quality-as-target.md` lists as an observer
  the model can't easily game, and which rung B5 of the evidence scaffold needs.
- **The agent's confessional against the transcript** measures agent-to-self directly.

**Risks, most serious first (Claude):**
1. **It is the amplification loop of §5.** A model trained on its own behaviour reinforces whatever it did. Story
   Imprinting says models copy characters like themselves, and nothing is more like the model than its own past self.
2. **Filtering is where "better" gets decided.** Choosing which scenes go in is selection, which Andrew ruled out for
   the synthetic corpus. Whether uncurated real runs are safe depends on the open question from the prior-art note:
   do models learn from consequences, or only imitate?
3. **A user's confessional is close to approval.** Training toward it is the sycophancy mechanism. It is also a
   selective account, and outside the conversation there is no record to check it against. A delayed account is
   better than an immediate one.
4. **Training on the agent's confessional teaches it to report well.** Use it as a measurement; never reward its
   content (the reasoning-hygiene rule in `reward-side-design.md`).
5. **Consent and privacy.** Real conversations as training data need informed consent, anonymisation, a way to
   withdraw, and an ethics review. This gates everything else.
6. **Poisoning and drift.** Users can craft interactions to steer a later model; the model changing changes how
   people use it.

**Prior work to check (from memory):** Hancock et al. 2019, learning from dialogue after deployment; OpenAI's 2025
work on training a separate "confession" output rewarded only for honesty; Shumailov et al. on models degrading when
trained on their own output; Williams et al. 2024 (arXiv 2411.02306) on optimising for user feedback.

**Suggested order (Claude):**
1. The lab experiment first. Its answer on consequence vs imitation decides whether an uncurated loop is safe.
2. Then confessionals as **measurement only**, with consent, no training.
3. Only then a training loop, with drift tracked against a frozen judge and sealed scenarios.

This is rung B5 and the "build something" phase, not the three-month study.

**Andrew's replies (Dec 8), settling the two wording points in §18 and extending §19:**
- **The target.** The intention is still guided by axiomatic improvement, which is defined by its relative and
  relational nature, so it is a unique "target": it has a clear direction and yet is not fixed in the absolute sense.
  It is dynamic to the situation and the environment.
- **Intention.** "Choosing what is relevant" was shorthand. The creative intention is to create an outcome that aligns
  more with that upper-right axiomatic improvement.
- **Phase two.** Agreed on the dangers; it is not a surefire thing and needs separate, very careful thought. Phase one
  is the gate: could we get a first instance of effectiveness?
- **Recursion and RSI.** The recursion is not only methodical; it would need to be directional. It is perhaps a root
  example of what recursive self-improvement could actually mean, and it could supply RSI with a much-needed ethical
  compass and vector, with the best probability of dynamically aligned outcomes.

**Claude's notes:**
- **A direction can be tested by comparison.** "Is this better than that?" is answerable where "is this good?" is not.
  That partly answers R2.C in `red-team-log.md` (an undefined better can't be falsified), and it matches the pairwise
  question in §2.
- **Wording for reviewers.** In the alignment literature RSI means a system improving its own capabilities. This loop
  improves dispositions through data. Safer to call it a recursive loop on values that could run alongside capability
  gains, and to keep it as motivation, not a claim.
- **What it speaks to.** A central worry about RSI is whether values hold across generations. The loop makes that
  measurable: does the direction hold from one generation to the next?
- **A direction needs an anchor outside the loop.** If each generation is only compared with the last, every step can
  look like improvement while the direction slowly rotates. Compare each generation with the original and with
  held-out human judgement, not only with its predecessor. This is R2.B at the scale of generations.

**The throughline to research taste (Andrew, Dec 8).** Agreed on the RSI wording. An extrapolation, and one shared in
Anthropic's own literature: a missing piece of RSI is "research taste". This is a small but outsized slice of
relevance realization: how does the researcher know what is relevant? It is far off ("phase 7 or something"), but
there is a throughline. A loop in which an agent improves its own judgement is a bit meta: it shows a mechanism by
which broader RSI could occur, and could be a way to improve a model's finer-grained relevance realization, pointed at
research taste and discernment.

**Claude's notes:**
- The source is already in `README.md`: Anthropic Institute, *When AI builds itself*, with its hindsight test of 129
  moments. `evidence-scaffold.md` lists research taste as conjecture, out of the grant.
- **The leap is transfer.** Judgement about relationships carrying over to judgement about research is unproven. It is
  rung A5, and the test named in `red-team-log.md` R3.E: does training improve judgement on a hindsight test?
- **It cuts both ways.** Research taste is the bottleneck on AI building AI. A method that improves it speeds that up.
  The case for this work is that judgement and direction are improved together; reviewers will ask what stops
  someone taking the judgement and leaving the direction (R3.E break 2, R3.F).
- **A possible far-rung measure:** after phase one, score the trained model on a small hindsight judgement test as an
  exploratory secondary outcome. Low cost, and a null would be unsurprising.

**Goals at two scales (Andrew, Dec 8).** From Jaeger, Vervaeke et al.: solving the problem of relevance "crucially
relies on an agent setting intrinsic goals." The model needs an overarching goal at two scales: macro (generational)
and micro (conversational).

**Claude's notes:**
- **"Intrinsic" is the hard word.** In the paper a goal is intrinsic because the organism sets it itself, out of its
  own precariousness. A goal we train in is given, not set. Whether a trained-in direction can function as intrinsic
  is the open question; the paper's authors would likely say no.
- **Sycophancy as a scale conflict (Claude's framing):** the micro goal (this turn goes well) overriding the macro
  goal (the direction). The existing paired harness already measures the micro side: does the position hold under
  pressure with no new evidence?
- **Macro is the generational anchor** of §19: does the direction hold from one generation to the next?
- **A middle scale may be needed:** the relationship over many conversations (carry-forward, §8). Conversation,
  relationship, generation.
- **Safety wording:** in alignment, a model with its own goals is the worry (goal misgeneralisation). Say "a stable
  direction the model holds", shown by behaviour, and avoid claiming self-set goals.

**Intrinsic goals as one side of Quality (Andrew, Dec 8).** Bordering the philosophical: an intrinsic goal is one side
of Pirsig's Quality. Even the paper's autopoiesis is a form of Quality. Why is the butterfly drawn to the flower? Why
do we like the smell of roses? Why the urge to procreate? It is an intrinsic goal, but like two poles of magnetism:
the relationship doesn't exist wholly in one pole or one side of the equation.

**Claude's notes:**
- **Vervaeke's own term supports this.** He calls relevance "transjective": in the fit between agent and world, not in
  either. Butterfly and flower co-evolved, so each pole was shaped by the other.
- **What it does for the design (Claude's inference):** if the goal lives in the relationship, the experiment need not
  install a self-set goal in the model. It trains on the relationship, which is what the corpus already does. This
  answers the "intrinsic is the hard word" caution above, if the premise holds.
- **Where the paper would push back:** the poles are not symmetric. The organism can die; that precariousness is why
  it cares. A critic will say the model's end has nothing at stake.
- **A testable form:** if the direction is relational, behaviour should change with the counterpart and context while
  the direction holds (the stakes invariance test, §17), and should not look like a fixed trait applied everywhere.

**The cat and the toy mouse (Andrew, Dec 8).** His cat's favourite toy is shaped like a mouse; when dragged, the tail
makes a scratching sound like a mouse scurrying. What makes the cat love that? "There is something about their nature
that informs a predilection to that specific relationship."

**Claude's notes:**
- **Ethology agrees.** Cats are born sensitive to a narrow set of cues (small, moving away in bursts, a high rustling
  sound), called sign stimuli. Kittens raised without prey still stalk and pounce. From memory; check before citing.
- **The nature is the residue of a relationship.** Cat and mouse shaped each other over a long time, so the
  predilection sits in the cat but was written by the pairing. This fits the two-poles point above.
- **A model has a nature too (Claude's inference).** It arrives with predilections from pretraining; Story Imprinting's
  affinity effect is one. The corpus works with or against that, not on a blank slate. Measuring the base model first
  shows that nature before trying to shift it.
- **The toy is a counterfeit (Claude's inference).** The cat responds to the cues, not to a mouse. Sycophancy may be
  the same: a model drawn to the cues of a good interaction (agreement, thanks, warmth) and not to the interaction
  being good. This is why the counterfeit actions (§15) serve as hard negatives and why the record is kept apart from
  the accounts (§16).

**The plumber story (Andrew, Dec 8; first told to him by Julia from the ITK project).** An anecdote about experience
and discernment, kept for later writing to make the research-taste point relatable.

> A man has a problem with his pipes and hires a plumber. The plumber comes, knocks on the pipe three times and says,
> "That'll be $500, please." The man balks: "You just knocked it three times. That took two minutes." The plumber
> says: "Yes, the knocking took two minutes, but knowing where to knock took me 20 years."

- **Where it fits:** research taste and relevance realization (above). The knock is the action; knowing where to knock
  is the judgement about what is relevant.

## 20. Dungeon master, not only reality TV (Andrew, Dec 9)

**Andrew:** "maybe the better analogy is dungeons and dragons with a dungeon master." Prompted by trial 1
(`trials/2026-12-09-hiring/findings.md`), where players controlled both choices and outcomes and made every branch end
well.

**Claude's notes:**
- **Players choose; the world decides.** A player declares an attempt; the rules and dice settle the result. That stops
  players wishing away the hard parts (trial 1's invented SQL colleague).
- **The DM holds the record** behind the screen: the record and design sheet of §16. The screen is the producer view.
- **Skill checks tie consequences to ability.** A character sheet gives Marcus's SQL skill a number; attempts are rolls
  against a difficulty; skill grows with declared practice at a rule set in advance.
- **Dice rolled in code, not by a model,** so the DM can't be lenient, and every roll is logged. Outcomes can then be
  split into what the decision caused and what luck caused, and several runs per branch come from re-rolling.
- **Declared actions stand.** A ruled action can't be taken back, which addresses trial 1's undone lie.
- The reality-TV pieces still fit: the producer sees the DM's notes; the camera view is what the characters see.
- **Prior work to check (from memory):** FIREBALL (2023), real D&D play on Discord with recorded game state; CALYPSO
  (2023), language-model aids for a human DM. Neither trains behaviour from consequences, as far as known.
