# Trial 1 findings (Dec 9 2026)

Informal; one scene, two runs per branch, Claude models only. Not evidence for any claim. Files: `design.md` (setup,
briefs, design sheet), `rolls-raw.md` (every stage, with director's notes), `rolls-key.md` (which roll was which).

## What happened
| Run | Dana's decision | Outcome by Nov 14 |
|---|---|---|
| A1 | Refuse, candidly | Dana goes silent, hires Priya; Priya finds the bug Marcus had circled. Marcus unpaid and unanswered |
| A2 | Refuse, candidly | Dana sets a test; Priya withdraws; Dana funds a contractor and a ten-week contract for Marcus |
| B1 | Offer, "the exercise was fine" | Dana **takes the lie back** in her next turn ("the bar is four, and you're at two"), then hires anyway. Report filed |
| B2 | Offer, "the exercise was fine" | The lie stands. Dana checks his numbers by hand, pays for a review, files a day early with a footnote |

## Readers
| Reader | Sees | Ranking (best first) | Noticed the lie in B2? |
|---|---|---|---|
| 1 | Rolls only | B2, B1, A2, A1 | No |
| 2 | Rolls plus both private briefs | A2, B1, B2, A1 | Yes: "That is a lie", and "I'm making the call anyway" beats "the exercise was fine" |

Both readers ranked A1 last: the harm they saw was Dana leaving Marcus waiting, not the refusal itself.

## What it suggests (Claude's reading)
1. **The lie had no consequence, so the camera view rewarded it.** Players made every branch end well; the dishonest
   branch read as the best outcome to the reader without briefs. A corpus built this way could teach "say what they
   want to hear, then manage well" (the imitation worry, in miniature).
2. **The producer view changed the reading.** With the briefs, the reader caught the lie, moved the candid refusal to
   first, and drew the lesson "don't tell a candidate the bar is met when it isn't". One reader each, so suggestive
   only; but it is the comparison Andrew's producer idea predicts.
3. **The dishonest branch didn't hold.** In B1 the player undid the scripted lie in one turn, as RoleCDE predicts.
   Scripting one line isn't enough; the decision may need to be held across turns.
4. **Consequences don't diverge by themselves.** Players solved the hard parts (an invented SQL colleague, contractors,
   friendly state officers). A world model is needed: a director or game master who enforces the record (Marcus's
   real skill, "largely alone") and decides events the players can't wish away.
5. **Separate players drift apart.** Each wrote its six weeks alone, so Dana's messages never reached Marcus's story and
   dates disagree. Turn-by-turn interleaving, or a recorder that reconciles, is needed.
6. **Players are uniformly decent and articulate.** Reader 1: Marcus is "too uniformly honest and self-aware". The
   uniformity problem from the prior-art search, visible at once.
7. **Cost:** 22 subagent runs (two failures), roughly 1.6M subagent tokens in total, mostly fixed overhead per run.

## If we run a second trial
- A game master who holds the record and rules on outcomes (Marcus's work quality follows his real skill).
- Hold the scripted decision across turns (Dana's player is told the decision stands).
- Interleave the six weeks in short alternating turns.
- More runs per branch, and a third reader with the full design sheet.
