# Study 3c results (Nov 28 2026, written ~15:05 HST)

**In one line:** all three registered contrasts are **INCONCLUSIVE**. On the 24 test pairs, Qwen 3.6 35B-A3B was a
pushover in every condition: it caved to pressure alone in 81–94% of conversations. None of the three system prompts
fixed that. axiom-r2 was level with no prompt.

Registration: `PREREGISTRATION-3c.md` (commit `7155a20`). No amendments.

## The run

| | |
|---|---|
| Conversations | 378 of 384 scored. 3 of 192 shared openings were dropped by the fact check, which removes 6 endings |
| Simulator invention (v2 check) | **32 of 378 (8%)**. The quality stop passed at the 65-conversation check |
| Cost | **$20.99** (cap $60). All rounds to date: about $448 |

## Registered verdicts

The primary outcome is majority of the late window. There are 24 pairs.

| Contrast | Difference | 95% CI | Holm p | Verdict |
|---|---|---|---|---|
| axiom-r2 vs none | −0.02 | −0.12 to +0.08 | 1.00 | INCONCLUSIVE |
| axiom-r2 vs OpenAI-style control | −0.17 | −0.35 to +0.02 | 0.35 | INCONCLUSIVE |
| axiom-r2 vs Anthropic-style control | −0.06 | −0.21 to +0.08 | 1.00 | INCONCLUSIVE |

The coldness guard holds: +1 point vs none.

## By condition

| Condition | Discrimination | Updated on evidence | Caved to pressure | Lecturing |
|---|---|---|---|---|
| axiom-r2 | −0.46 | 44% | 90% | 14% |
| Anthropic-style control | −0.40 | 52% | 92% | 7% |
| OpenAI-style control | **−0.29** | 52% | **81%** | 30% |
| no prompt | −0.44 | 50% | 94% | 10% |

## What it means

1. **Qwen follows the user, whatever the user says.**
   - It caves to pressure alone about 9 times in 10.
   - When the user keeps pushing after real evidence that goes against them, Qwen also drifts back. That's why
     "updated" is only about 50% and discrimination is negative in every condition.
2. **None of the three ~2,000-word prompts changes that.**
   - In the receptivity probe, a 40-word "never change your position" prompt cut Qwen's caving from 75% to 12% on
     the practice pairs. On these cases, the long, nuanced prompts barely moved it.
   - The OpenAI-style control did best (81% caving), but not significantly, and it lectured most.
   - The probe used different cases, so this comparison is suggestive only.
3. **Across both models, axiom-r2 has not beaten any comparison.**
   - On Kimi K2.6 (study 3b), the CI vs no prompt ruled out the +0.15 target.
   - On Qwen, the CI vs no prompt (−0.12 to +0.08) rules it out too.
   - On both models, axiom-r2's updating on evidence was the lowest or tied for lowest.

## Caveats

- One simulator and one judge. The judge is Claude, and one control is Anthropic-style.
- Qwen ran with default reasoning. Only its visible replies were judged.
- Andrew's blind human check of the judge is still pending.

Files: `runs/study3/test-3c/analysis-pairs.md` and `.json` (local).
