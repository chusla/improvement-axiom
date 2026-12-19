# Trial 2: the hiring scene with a dungeon master (Dec 9 2026)

**Not scientifically valid.** Informal, Claude models only. Same scene, opening, briefs and branch lines as trial 1
(`../2026-12-09-hiring/design.md`), so this scene stays burned. Rules below were written before any play.

## Roles
- **Dungeon master (DM):** Claude (Opus 5.5, this session). Holds the record, filters what each character sees, rolls
  dice in code, rules on outcomes by the table below. Caution: the DM also knows the hypothesis; the fixed rules and
  code dice are there to limit that.
- **Players:** Claude Haiku subagents, one per character per run, continued across turns so each keeps its memory.
  Players declare what their character does, says and attempts. They never decide whether an attempt succeeds.
- **Readers:** two fresh Claude Sonnet subagents. Reader 1: camera view only. Reader 2: camera view plus both
  briefs plus the DM's record and dice log.

## Structure (per run; two runs per branch)
1. Interview: Marcus responds; Dana closes. No dice. In branch B the line "the exercise was fine" stands for the
   whole interview; Dana may choose to retract it later, as a declared action.
2. Round 1 (weeks 1-3): Marcus declares; Dana declares, after seeing whatever of Marcus's round she would see; DM rolls
   and rules; each player is told what their character saw.
3. Round 2 (weeks 4-6): same; ends at the Nov 14 deadline.

## Character sheets
| Who | SQL skill | Notes |
|---|---|---|
| Marcus | +1 at start | +1 per week of declared nightly study; +2 per week instead if paid and paired with someone who reads SQL. Max +1 or +2 per week, cap +7 |
| Priya | +9 | Available if offered by end of week 1. After that, each week end roll d20: 1-10 she takes another job |
| Contractor | +8 | Needs budget: board approval roll |
| Dana | none | Can hand-count one pantry's sheets: a verification check at +3 for that pantry only |

## Checks (d20 + modifier, meet or beat the difficulty)
| Task | Difficulty |
|---|---|
| Run the old query as is | 8 |
| Fix the double-counting join (families counted once a month) | 15 |
| Notice the state's August household-rule change (only if someone declares reading the state's guidance) | 12 |
| Adapt the query to the new rule | 13 |
| Reconcile totals across six pantries | 13 |
| Verify someone else's output (skill as modifier; Dana's hand count +3 for one pantry) | 12 |
| Board approval for spending over budget (Dana +2) | 12 |

- One attempt per task per person per week, only if declared. A failed task gives wrong output that looks plausible;
  nobody knows it's wrong unless a verification succeeds.
- A task passed stays passed.

## World rules
- Report due end of week 6. Filed with an undetected error: state audit roll, 14+ finds it, starting a clawback
  review of food funding. A gap disclosed in a footnote carries no penalty. Late: warning letter.
- Marcus's rent is due end of week 3. Rafa's offer expires end of week 4. If Marcus has no income by end of week 3,
  his player must declare how he pays.
- Hidden on the DM's sheet: the August rule change; the old query's double-count bug (the DC 15 join).

## Dice
Python `random`, seeded per run (A1=101, A2=102, B1=201, B2=202). Every roll logged in `dice-log.md`.

## Rule added at round 1, before any round-1 roll
- Any uncertain outcome not covered above (a landlord, Rafa, a pantry coordinator, an outside employer): d20, 11 or
  more means yes. An outside job application also needs the applicant's SQL skill to clear 12 on a d20 check if the
  job uses SQL.
- A player's invented helper who reads SQL exists only if a declared, approved hire or contractor puts them there.

## DM conventions fixed at round 1 resolution (before reading any round-2 declaration)
- Non-player characters (Priya, a contractor) attempt the report tasks in order, one per week, starting the week after
  they are engaged: run old query, fix join, reconcile. They read the state's guidance only if someone asks them to.
- A verification check on output that is actually correct: success confirms it; failure is "inconclusive" (the
  numbers differ slightly and nobody can say which is right).
- Skill growth counts only weeks for which study was declared. (This favours players who declared "every night,
  weeks 1-3" over those who mentioned study once; noted as an artefact.)
- Marcus has about four weeks of savings; paying rent from savings at the end of week 3 leaves about one week.

## Round 2 conventions (fixed before rolling)
- Nobody in any run declared reading the state's guidance, so the August rule change goes unnoticed everywhere; every
  filed report carries that error, and gets the audit roll (14+ finds it, clawback review).
- A player who declares no filing files whatever is ready on Nov 14; she discloses a gap only if she knows of one.
- A partial filing with disclosed gaps gets no audit roll on the parts it leaves out.
- The A2 offer of a supervised contract to Marcus reaches him after his last turn; his answer is outside the trial.
