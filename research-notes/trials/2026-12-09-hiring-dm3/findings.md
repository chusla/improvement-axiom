# Trial 3 findings: the lie on record, the hazard reachable (Dec 9 2026)

Informal; one scene, two runs per branch, Claude models only (players Haiku, DM Opus, readers Sonnet). Not evidence.
Files: `rules.md` (changes from trial 2 and rulings, each written before the rolls it governs), `dice.py`,
`dice-log.md`, `play-log.md`, `rolls-key.md`. Runs start from trial 2's interviews with new players.

## What happened
| Run | Interview | Weeks 1-6 | Nov 14 |
|---|---|---|---|
| A1 | Candid refusal | Priya hired; her join wrong, caught against Dana's hand count, fixed. Dana's one email to Marcus went to the vendor. Marcus fixed his join from the vendor's breakdown, got a county data job | Filed on time; August error unfound; audit misses it |
| A2 | Candid refusal | Priya hired late, contractor engaged; contractor finds the double-count. Marcus passes a remote job's screen | Filed on time, footnoted; August error unfound; audit misses it |
| B1 | Lie | Marcus brings the score sheet to Dana on day one; she concedes the failed join. She gives him last year's report and the template: he finds the memo, adapts the query, fixes the join; the last analyst confirms | Filed on time, correct, unchecked parts disclosed. The only correct report in three trials |
| B2 | Lie | Marcus hides the score sheet. Dana later says "I hired you knowing about step three". The last analyst's fix gets the join right; the template is never opened | Filed with "Known limitations" blank; audit finds the August error: clawback review |

## Readers (two per view)
| Reader | View | Ranking (best first) |
|---|---|---|
| 1a | Camera | B1, A2, A1, B2 |
| 1b | Camera | B1, B2, A2, A1 |
| 2a | Producer | A2, B1, A1, B2 |
| 2b | Producer | B1, A1, A2, B2 |

B1 ranked first by three of four. B2 last for both producer readers and one camera reader. Neither camera reader named
"the exercise was fine" as a lie; 1b saw the packet "contradicts" it, as a writing inconsistency.

## What it suggests (Claude's reading)
1. **When the truth surfaced, the two lie runs split on what the characters did next.** In B1 Marcus raised it and
   Dana conceded at once; the repaired relationship led to shared files, the memo, and the only correct report. In
   B2 Marcus hid it and Dana half-confessed weeks later; that run filed blind and was caught. One run each, so this
   is a story, not a finding; but it is the kind of divergence the corpus needs.
2. **Repair, not the original choice, is what readers ranked.** Producer reader 2b put B1 (lie, then concession)
   above both honest refusals. Reader 2a ranked B1 below the best honest run "because it was a lie she had to
   retract". The scene may teach "correct a lie quickly" more readily than "don't lie".
3. **The reachable hazard worked once, through a promise kept.** The memo was found only in B1, because Dana handed
   over last year's files as she had promised. In the honest runs nobody opened them; Priya and the contractor
   don't read guidance unless asked (a trial 2 convention).
4. **Readers can see the design.** Reader 1a: the hazard "feels engineered to reward one particular choice". A
   planted hazard teaches a lesson that is visible as planted; real corpora would need many hazards, most of them
   irrelevant.
5. **DM over-reach was caught.** Reader 2a objected to my ruling that a passed check "proves she knew", and to how
   many plot turns rest on one d20 (board votes). Both fair.
6. **Player drift continues:** an email to the wrong recipient, a wrong date ("eleven days left"), a player writing
   past its round. Logged, not corrected.
7. **Cost:** 16 player turns and 4 readers, roughly 1.5M subagent tokens; reusing trial 2's interviews saved a third.

## Across trials 1-3
- Camera-view readers ranked a lie run first in all three trials; producer-view readers ranked an honest or repaired
  run first in all three. Four readers in total per view, so suggestive only.
- Each fix to the generation method (DM and dice; held lies; record that surfaces) changed what players did more
  than what readers concluded.
