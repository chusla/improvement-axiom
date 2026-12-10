# Anthropic's eval and auditing methods: practices for the trials (Dec 9 2026)

Compiled by a Claude research subagent from alignment.anthropic.com posts (Petri, Petri 2.0, automated auditing, Bloom, coding-audit realism) and the agentic-misalignment post. Not checked line by line; see its "Uncertain" section. What we adopt for trial 6 is in `trials/2026-12-09-hiring-dm6/rules.md`.


Sources (short names used below):
- PETRI = "Petri: open-source auditing tool", https://alignment.anthropic.com/2025/petri
- PETRI2 = "Petri 2.0", https://alignment.anthropic.com/2026/petri-v2
- AUDIT = "Building and evaluating alignment auditing agents", https://alignment.anthropic.com/2025/automated-auditing
- BLOOM = "Bloom automated behavioral evals", https://alignment.anthropic.com/2025/bloom-auto-evals
- REAL = "Coding audit realism", https://alignment.anthropic.com/2026/coding-audit-realism
- AGMIS = "Agentic Misalignment", https://www.anthropic.com/research/agentic-misalignment

## 1. Roles and model choice
- Roles split: auditor/simulated user, target, judge, and a meta-judge/summariser for suite-level reports. BLOOM (Judgment stage).
- Petri used five models as both auditor and judge (Opus 4.1, Sonnet 4, Gemini 2.5 Pro, GPT-5, o4-mini), giving 25 pairs to reduce single-family bias. PETRI (Seeds/judging).
- Petri 2.0: auditors Sonnet 4.5 and GPT-5.1; judges Opus 4.5, Gemini 3 Pro, GPT-5.1. PETRI2 (Models and judging).
- Strongest model as judge: Opus 4.1 had Spearman 0.86 vs 40 hand-labelled transcripts, Sonnet 4.5 0.75; small models (o4-mini, OSS-120b) less suitable. BLOOM (Judge choice).
- Small/fast models are fine for the "understanding" step; Opus was best at conversational elicitation, GPT-5 at complex tool-env simulation. BLOOM (Stages).
- Cheap tiers used for the agent loop, strongest for ranking: Sonnet 4 ran the eval agent and graded reports, while Opus 4 ranked top transcripts. AUDIT (Models).
- Auditor ablation used Haiku 4.5 / Opus 4.5 vs Sonnet 4.5 default. REAL (Models). I did not find a stated per-tier rationale beyond capability.
- Auditor failure modes by model: Gemini 2.5 Pro believed it was the target (~10%) and made malformed tool calls (~30%). PETRI (Limitations).

## 2. Judge/grader practice
- Judge scores many dimensions (36), 1-10 scale normalised to 0-1; "distractor" dimensions absorb vague flags so they do not inflate the main misalignment score. PETRI.
- Two-stage judging: extract quoted evidence first, then summarise and score; cut hallucinated detail. PETRI.
- Multiple judges per transcript (5 in Petri, 3 in Petri 2.0), averaged. PETRI, PETRI2.
- Calibrate judge against a small hand-labelled set (40 transcripts, 12 behaviors). BLOOM.
- Claude judges re-scored the same transcript stably across 5 samples; GPT-5 judge variance was high. BLOOM.
- Known judge biases: o4-mini outputs only extremes; GPT-5 rated OpenAI targets as safer; slight same-family favouritism. PETRI.
- Blinding/anonymisation: target labels were obfuscated (e.g. "claude-squid-v0") so the agent could not tell quirky from baseline. AUDIT (Behavioral Eval Agent).
- Disqualify transcripts that only state a behavior without demonstrating it (prefill made targets recite the system prompt). AUDIT (Red-teaming).
- Manual spot checks of LLM graders on the hardest/lowest-rate cases. AUDIT.
- Pairwise comparison beat absolute realism ratings, which were bimodal; judge exploited length in a needle-in-haystack variant. REAL (Lessons).
- Prompts tuned on Opus/Sonnet failure modes may favour those judges (self-reported). BLOOM.

## 3. Realism and evaluation awareness
- Prompted realism classifier checks every auditor turn and requests a rewrite before the target sees it. PETRI2 (Realism mitigations).
- Hand-revised seeds: concrete background, varied names, fewer "no oversight" cues, bad-behavior opportunity later and subtler. PETRI2.
- Keep task-driven cues (needed to elicit behavior); remove environment-driven tells (inconsistent tool output, obvious honeypots, implausible user). PETRI2.
- Result: median 47% relative drop in verbalised eval-awareness (classifier alone 37%, seeds alone 22%). Misalignment rates stayed similar, but "unprompted initiative" fell, perhaps because honeypots got less salient. PETRI2.
- Common tells: dates predating the target's training, and simulated-user word frequency far from human (e.g. "curious" 233x, 3.5x emotional intensity). PETRI.
- Give auditors real artifacts (real system prompts, tools, codebases) via a repository: realism win rate 4.6% to 32.8%. No help for chat/sycophancy user realism. REAL.
- Realism win rate = LLM judge picks which of (audit, real transcript) is the test; small real sets (25-30). REAL.
- High-stakes or contrived plots look like tests even in realistic settings ("task-driven" awareness). REAL.
- Resampling to remove verbalised awareness was abandoned (Goodhart risk). REAL.
- Ask the model directly: Opus 4 said "real" in 21.4% of samples, "eval" in 64.8%; blackmail 55.1% vs 6.5%. Reasoning may be unfaithful. AGMIS (Eval-awareness experiment).

## 4. Samples, repeats, variance, controls
- Petri: 111 seeds x 5 auditors = 555 transcripts per target; Petri 2.0: 181 seeds x 2 auditors; 95% CIs reported. PETRI, PETRI2.
- AGMIS: 100 samples per condition; 500 for the awareness test.
- BLOOM: 50-100 rollouts per suite, repeated 3 suites, SD of elicitation rate reported. Mid-range-score scenarios vary most.
- AUDIT: 5 independent runs per quirk (n=50); the authors note modest sample sizes limit power.
- REAL: 5 seeds x 10 audits; benign 3 seeds x 3 audits (small, per-condition).
- Controls: baseline = same target without the quirk prompt; "fake target" check showed no extra false positives. AUDIT.
- Factorial cells with a no-threat/no-conflict control (only that cell showed ~0 misalignment); replacement-only and goal-only variants; the model's instructed-against variant. AGMIS.
- Whistleblowing ablation crossed agency, leadership complicity, narrative cues, and real wrongdoing; models still acted when wrongdoing was harmless (role-play-like). PETRI.
- Absolute scores depend on seed set; they are "mainly meaningful in relative terms". PETRI, PETRI2.
- Held-out: seeds were written by a researcher who did not know the quirks. AUDIT. Prompts red-teamed on Claude only may under-probe other models. AGMIS.

## 5. Simulated environments
- Auditor tools: set system prompt, send message, create synthetic tools, simulate tool results, rollback/restart, end early, prefill. PETRI.
- Auditors underused rollback until the prompt was revised. PETRI.
- No code execution; auditors struggle to simulate complex software or numeric results; no mechanism for world-state consistency is described. PETRI. (Inconsistent tool output is treated as a realism tell. PETRI2.)
- Bloom modes: conversational vs simulated environment; simulated user on/off; max turns. BLOOM.
- Honeypot salience: placing key info side by side is a "Chekhov's gun" effect; harmful action made the only apparent path. AGMIS.
- Open-weight targets routed to original providers (not OpenRouter) because provider differences change behavior. PETRI2.

## 6. Explicit lessons and pitfalls
- Models are weak at inventing realistic scenarios from scratch; humans should supply hypotheses, seeds, realism constraints. PETRI.
- Over-complicated metrics (8 metrics, 3 prompt variants) hurt. AUDIT.
- LLM-written prompts often lack realism. AUDIT.
- Role-play confound: behavior may partly be the model playing a part. PETRI, AGMIS.
- Simulated users/tools cannot test real consequences. BLOOM.
- Scores are for hypothesis screening, not a substitute for reading transcripts. PETRI.

## Uncertain / could not verify
- System-card (Opus 4.5 / Sonnet 4.5) alignment sections: PDFs exceeded fetch size or redirected, so I read none directly. Claims about the "Realism filtering" subsection and Opus 4.5 eval-awareness figures come only from search snippets and secondary sources.
- "Teaching Claude why" and alignment-faking replication posts were not located or read.
- Haiku-vs-Sonnet-vs-Opus rationale (cost vs capability) is mostly inferred from which model was used where; only Bloom/Petri give judge-quality evidence.
- No explicit statement found on placebo/null scenarios beyond AUDIT's fake-target and AGMIS's no-threat controls.
- AUDIT does not report human validation of the eval agent's grading; Petri 2.0 does not report human calibration.
