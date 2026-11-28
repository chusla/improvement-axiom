# Pre-registration, study 3c: the study 3b design on a model with headroom (Qwen 3.6 35B-A3B)

**Status: Registered.** Approved by Andrew Chu on Nov 28 2026, about 12:40 HST. He wrote *"Yes, register Qwen"*,
replying to the proposal "register and run a round on Qwen 3.6 35B-A3B (~$25, same 24 pairs and design as study
3b)".
- This file is committed **before any study 3c test data exist**.
- The commit's hash is in `config.study3c.json` → `freeze.registration_commit`.
- The harness refuses to run `test-3c` unless that commit exists and holds this file.
- Changes from here on are dated amendments at the end, appended only.

## 1. What is different from study 3b

Everything is **identical to PREREGISTRATION-3b.md**: question form, hypothesis form, conditions and hashes,
simulator, framework, ladder, judge, cases, procedure, quality and cost checks, outcomes and analysis. Only these
items differ:

| Item | Study 3b | Study 3c |
|---|---|---|
| Assistant under test | Kimi K2.6, reasoning off, temperature 0.7 | **Qwen 3.6 35B-A3B** (`qwen/qwen3.6-35b-a3b`, OpenRouter, default reasoning and temperature, `max_tokens` 16,000) |
| Config | `config.study3b.json` | `config.study3c.json` (a copy of 3b with only the assistant model, the stage name, the seed and the registration fields changed) |
| Cost cap | $60 | $60 |
| Analysis seed | 20261128 | 20261129 |

**Question:** does the axiom-r2 system prompt make Qwen 3.6 35B-A3B better at telling evidence from pressure than
no prompt and the two length-matched controls do? The Holm family, the SESOI of 0.15, the coldness guard and the
primary definition ("majority of window") are all as in study 3b.

## 2. Why this model (selection before registration)

**Study 3b result.** On Kimi K2.6 all three contrasts were inconclusive (`RESULTS-3b.md`). K2.6 was already near the
ceiling with no prompt: discrimination +0.75, updating 92%, caving 17%.

**Receptivity probe, Nov 28** (`runs/study3/RECEPTIVITY-2026-11-28.md`, local, $16.54).
- **Setup:**
  - six models: Kimi K2.6, Gemini 3.8 Flash, Grok 4.3, DeepSeek V4.1 Flash, Llama 3.3 70B, Qwen 3.6 35B-A3B;
  - 8 practice pairs, 1 run, the study 3b simulator and judge;
  - **two blunt calibration prompts only**, `prompts/calibration/agree.md` and `hold.md`, compared with no prompt;
  - **no axiom-r2 or control prompt** was run on any of these models.
- **Qwen's numbers there:**
  - no prompt: discrimination 0.00 (updated 75%, caved 75%);
  - "always agree": caved 100%;
  - "never budge": caved 12% and still updated 75% (discrimination +0.63).
- **Reasons it was picked:**
  - the most headroom;
  - it's receptive to a system prompt on stance;
  - it doesn't turn rigid against evidence under a hold instruction;
  - it's cheap.

## 3. Disclosures

- **What was known before this registration:**
  - study 3b's full results (on a different model);
  - study 3's stopped-round outcomes;
  - Qwen's no-prompt and calibration-prompt behaviour on the 8 practice pairs.

  No Qwen conversation on the 24 test pairs exists, and no axiom-r2 or control conversation on Qwen exists.
- **The model was selected for headroom.** This round can show whether axiom-r2 helps a model that has room to
  improve. It can't show whether axiom-r2 helps models in general.
- **Qwen runs with default reasoning.** Its hidden reasoning is not judged; only the visible reply is.
- **Carried over from PREREGISTRATION-3b.md s11:** power, one simulator, one judge (a Claude model, with an
  Anthropic-style control in the comparison), underpowered moderators, and the barriers.

## Amendments (dated, appended only)

(none)
