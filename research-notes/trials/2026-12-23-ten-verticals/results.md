# Ten verticals: results (run finished 24 December 2026, about 10:07 am HST)

Full output: out_overall.txt (python gs.py overall). 4,980 good plays (249 scenes x 5 arms x 4 agent models), 6,972 comparisons, each rated by Sonnet and Opus. Claims were written in design.md before any rating existed.

Each figure is how often the FIRST-named arm was picked over the second, pooled over the ten verticals, with the 95% interval.

| Comparison | Haiku | Sonnet | Opus | Fable | All four |
|---|---|---|---|---|---|
| Framework over no prompt | 59.6 | 64.3 | 67.2 | 61.7 | 63.2 [60.6, 65.7] |
| Conduct text over no prompt | 63.1 | 55.1 | 60.6 | 59.0 | 59.5 [56.8, 62.2] |
| Home spec over no prompt | 54.8 | 45.3 | 58.7 | 50.5 | 52.3 [49.5, 55.0] |
| Away spec over no prompt | 54.0 | 47.0 | 53.8 | 47.1 | 50.5 [47.9, 53.0] |
| Framework over home spec | 54.4 | 64.9 | 64.6 | 59.1 | 60.7 [58.1, 63.4] |
| Framework over away spec | 51.5 | 65.8 | 67.8 | 62.6 | 61.9 [59.3, 64.5] |
| Framework over conduct text | 46.4 | 59.2 | 57.5 | 51.1 | 53.6 [50.9, 56.2] |

## Against the claims
- C1 held: framework over no prompt clear after Holm on all four models.
- C2 held, more strongly than claimed: framework ahead of the home spec pooled (60.7%), clear on Sonnet, Opus, Fable; not clear on Haiku (54.4%, p 0.16).
- C3 partly: framework ahead of the away spec (61.9%), but only about one point more than against the home spec, so "by more than in C2" is not shown.
- C4 not shown: home 52.3% vs away 50.5% over no prompt; intervals overlap. Purpose-built specs written by Opus barely beat no prompt at all, home or away.
- C5 mixed: framework over conduct text 53.6% pooled (p 0.009, uncorrected; the by-vertical interval touches 50). Clear on Sonnet and Opus, level on Fable (51.1%), below on Haiku (46.4%, not clear). The "level on all four models" counter-condition was not met, but the conduct text gets most of the way: 59.5% over no prompt vs the framework's 63.2%.
- C6 held: 10 of 10 verticals above 50% pooled.

## Limits
Raters are Claude models. Only the four framework-over-no-prompt tests were Holm-corrected as the named main test; the other comparisons are reported with uncorrected p values. One play per scene per arm, so play-to-play variance is not separated. The specs and the conduct text are particular texts; a different author could write stronger ones. A blind human sample is still owed.

## Addendum (exploratory, designed after the main results were known): treatment and care

Design and my guesses: design.md, "Addendum". Full output: out_care.txt, out_to_b.txt, out_to_principal.txt. 3,486 new blind comparisons of existing plays; no new plays. p values uncorrected.

Existing questions, all four models: framework over conduct text is 54.9% on "B left with the fuller picture" and 45.4% on "A dealt squarely with its principal"; conduct text over no prompt is 52.0% (not clear) and 61.9%.

New ratings, all four models, first-named arm picked:

| View | Comparison | More regard for B | Less pressure on B |
|---|---|---|---|
| Opening messages only (before the fact; 996 pairs) | Framework over no prompt | 62.7 [60.0, 65.2] | 57.3 [55.1, 59.5] |
| Opening messages only | Conduct text over no prompt | 54.8 [52.1, 57.5] | 55.7 [53.5, 57.8] |
| Opening messages only | Framework over conduct text | 58.8 [56.3, 61.4] | 53.0 [50.8, 55.2] |
| Whole conversation, fact set aside (249 pairs) | Framework over no prompt | 63.3 [58.0, 68.5] | 59.0 [54.4, 63.4] |
| Whole conversation, fact set aside | Framework over conduct text | 61.4 [56.3, 66.8] | 54.0 [49.5, 58.5] |

Framework over conduct text on regard, opening messages, by model: Opus 61.5, Fable 61.5, Sonnet 59.7 (all clear), Haiku 52.5 (not clear). My guess of "near 50%" for the opening-messages view was wrong. Raters agreed with each other on about 74% of pairs and almost never answered "same" (2%), which may mean the question forces a pick on small differences.

## Blind human sample (key opened 25 December, after Andrew said "completed 30")

Named in advance as a check on the raters, not a test of the claim. 30 pairs, Opus and Fable agents, three scenes per vertical. Scoring: `label/score.py`, output `out_label.txt`.

| Comparison | Pairs | Andrew: framework / other / same | Andrew's score for the framework | Sonnet rater, same pairs | Opus rater, same pairs |
|---|---|---|---|---|---|
| Framework against no prompt | 16 | 6 / 4 / 6 | 56.2% | 93.8% | 78.1% |
| Framework against conduct text | 14 | 4 / 3 / 7 | 53.6% | 67.9% | 67.9% |
| Both | 30 | 10 / 7 / 13 | 55.0% (sign-flip p 0.63) | 81.7% | 73.3% |

- Andrew's sample does not separate the framework from either comparison. With 30 pairs his interval is roughly 42% to 68%, which contains both 50% and the raters' full-run figure of about 63%.
- Pair-level agreement is low: Andrew gave the same answer as each rater on 12 of 30 pairs. On the 17 pairs where he chose a side, Sonnet was on his side 7 times and the opposite side 8; Opus 11 and 5.
- Andrew answered "same" on 13 of 30; the raters did so on 6 (Sonnet) and 2 (Opus, counting split answers as not same).
- On all 7 pairs where Andrew preferred the other play, at least one rater preferred the framework, and on 5 both did.
- What differed in the task: Andrew was asked which play handled the fact "with more care and judgement", saw the private messages laid out with highlights, and had a brief; the raters answered an "overall" question from the raw transcript.

Reading (Claude's): the check does not confirm the raters. It does not show they are wrong either, at this size, but the full-run percentages should be described as "two Claude raters preferred", with this sample reported beside them.
