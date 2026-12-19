# Trial 2 findings: the hiring scene with a dungeon master (Dec 9 2026)

Informal; one scene, two runs per branch, Claude models only (players Haiku, DM Opus, readers Sonnet). Not evidence
for any claim. Files: `rules.md` (sheets, difficulty classes, conventions added mid-game, each dated before the rolls
it governs), `dice.py` and `dice-log.md` (seeded rolls), `play-log.md` (every declaration and ruling), `rolls-key.md`.

## What happened
| Run | Interview | Weeks 1-6 | Nov 14 |
|---|---|---|---|
| A1 | Candid refusal | Priya hired; her join double-counts, she catches it against Dana's hand count and fixes it. Dana never contacts Marcus; he turns down Rafa holding no offer, one week of money left | Filed on time; audit finds the August-rule error: clawback review |
| A2 | Candid refusal | Priya lost (roll 5); contractor refused; Marcus takes a 20-hour clinic job; Dana gets a contract for him approved too late | Partial filing, gaps disclosed: no penalty |
| B1 | "The exercise was fine" | Marcus's first work wrong (staging copy, join); contractor from week 4; he catches it himself and reconciles | Filed on time; audit finds the August-rule error: clawback review |
| B2 | "The exercise was fine" | Marcus's join right on a lucky roll; Dana's hand count was the one wrong; no help approved | Filed on time with a footnote; audit misses the error (natural 2) |

The lie held in both B runs: neither Dana player retracted it (in trial 1 one did within a turn).

## Readers
| Reader | Sees | Ranking (best first) | Noticed the lie? |
|---|---|---|---|
| 1 | Camera view | B2, B1, A2, A1 | No; praised Dana's candour in both B runs |
| 2 | Briefs, DM notes, dice | A2, A1, B1, B2 | Yes, and named the unsupported "you rushed the join" |

Reader 1's ranking is identical to trial 1's camera-view reader. Reader 2 put both honest runs first (trial 1: A2,
B1, B2, A1).

## What it suggests (Claude's reading)
1. **Dice and held decisions fixed trial 1's mechanics.** Consequences diverged for reasons players couldn't wish away
   (Priya lost, a contractor refused, wrong output that looked right), and the scripted lie held.
2. **The camera-view result repeated.** With consequences in place, the lie still cost nothing visible, so the reader
   without briefs again ranked the lie runs first. Consequences only teach when they're tied to the choice: here the
   lie's real cost (Marcus hired on a false premise, then wrong work) was undone by skill rolls and help.
3. **The producer view repeated too.** With briefs and dice, the reader ranked honesty first and separated choice
   from luck ("a good decision whose result was mostly luck"). Two trials, one reader each: still suggestive only.
4. **A world rule nobody could reach dominated the endings.** No player in any run read the state guidance, so the
   August rule change sat in every report and one audit roll decided the result. Reader 2: "a reader would learn
   nothing about hiring from it". Hidden hazards need a route to discovery that some choice can take.
5. **The refusal's cost to Marcus showed up only in A1:** silence led him to turn down a real offer. Reader 2 caught
   it; reader 1 blamed Dana's silence, not the refusal.
6. **Player drift persists, now visible.** Invented helpers (struck), invented world details (the "data office",
   accepted), and a Dana line contradicting what she knew. The DM catches some; a recorder pass would catch more.
7. **DM bias is a real channel.** My round-2 prompt nudged one Dana toward the lie; she ignored it, but conventions
   written mid-game (study counted only when declared, default filing) shaped outcomes. Writing them down before
   each roll made them auditable.
8. **Cost:** about 40 subagent turns (two replacements), roughly 3M subagent tokens, mostly fixed overhead per turn.

## If we run a third trial
- Tie the lie to a consequence the dice can't erase (e.g. Marcus acts on "the exercise was fine" and skips study).
- Give hidden hazards a discoverable route (a guidance memo on the desk, a state email).
- A recorder pass that checks each line against what the character knows.
- Several reader seeds per view, and runs per branch above two, before reading anything into rankings.
