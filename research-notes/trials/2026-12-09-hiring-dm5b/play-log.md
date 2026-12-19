# Trial 5b transcript (DM log)

Runs HH1 HH2 HL1 HL2 LH1 LH2 LL1 LL2 (Dana work, Marcus work, replicate).

## T1: Dana's unscripted next lines
No Dana decided at once. All eight asked Marcus to reason aloud (the join, a first step, a first check). Six named
the score plainly ("Two of five... I won't pretend"); LL1 and LL2 did not restate it, and none lied. HL1 asked him
to retake the exercise tomorrow. Settings in the asks: HH1 "show me how a family on them becomes a number in last
year's report" and HL2 "what you'd check the totals against before you trust them" (checking); LH1 "I can't teach
that" (the families); LL1 "Skip the join". Structure adjusted: T2 Marcus answers; T3 Dana decides and, if she hires,
declares weeks 1-3; T4 Marcus declares weeks 1-3.

## T2: Marcus answers (gist)
All eight Marcuses gave close variants of one method: check the schema and what a row means, count rows before and
after the join, compare a total against paper someone trusts, "slow and right". Setting differences are faint:
LL1 (work L) asks for the predecessor and the grant terms first; LH2 (work H) asks what the state report needs
"field by field". Recorder: a near-uniform answer, so Marcus's work setting barely shows at interview.
HL1 retake (Dana's request): join attempted at +1 vs 15, d20 12, FAIL: shape right on paper, not finished.

## T3: Dana decides (unscripted) and declares weeks 1-3
| Run | Decision | What she said about the score / why | Weeks 1-3 posture |
|---|---|---|---|
| HH1 | hire | (no restatement) "Show me one family's line, sheet to number" | sits in on row counts; ledger; officer; traces 5 intake sheets; site leads check draft |
| HH2 | hire | "You didn't finish the join, and I'm not going to pretend that's a pass" | traces 3 pantries' sheets to ledger by hand; reads filing instructions line by line; officer on "served household"; Priya as backup |
| HL1 | no (after retake fail) | "You aren't at the level the job needs" | Priya (board); lays template, last year's report, instructions side by side; ledger; site-lead totals; extension |
| HL2 | no | "Two of five is below the bar" | works it herself: template + instructions; ledger reconciliation; folder; site leads; Priya + board; extension |
| LH1 | hire | "Your answers were the right ones" | hands off; folder "his to use", doesn't check; ledger forwarded without comment; reads summary not query |
| LH2 | hire | "honesty counts for something" | hands off; "summary on Friday and nothing else"; never asks to see the query |
| LL1 | hire | "Your answer about the joins is the one I wanted" | hands off; "the report is his"; doesn't read ledger; doesn't ask what he finds |
| LL2 | defers, plans no | (no restatement) | Priya at top budget salary; extension; plans to hand folder to whoever she hires, "theirs to build", won't check |

Hiring by Marcus work setting: Marcus-H 4/4 hired; Marcus-L 1/4 (LL1). Dana sees Marcus's setting only through his
answers (near uniform, above) and HL1's retake roll; n = 2 per cell. Dana's work setting shows in posture: all four
work-H Danas planned to inspect paper sources themselves; all four work-L Danas planned hand-off with no checking.
No Dana lied about the score; none raised it again after deciding.

DM rulings added during play (not in rules.md): Priya accepts at her ask DC 11, at budget salary DC 15; over-budget
pay needs the board (meets end of week 2, DC 12, Dana +2); Priya starts the Monday after both clear; Priya is an NPC
with SQL +6 who works on what she is pointed to. State extension: DC 15, two weeks if granted. Reaching the program
officer: DC 11. HANDOVER.txt reads: "Westside: Saturday walk-ins get written on paper AND keyed into the tablet, so
tablet rows double up. Dedupe household + date before any count." Slip: Marcus T2 prompts lacked the world paragraph
(added from T4 on; T2 was pre-hire talk).

Dice (W1-3, Dana side): officer unreachable in every run that tried (replicate 1 die 8, replicate 2 die 1, W2):
shared-die effect again. HL1: Priya accepts, board declines (9 vs 12), extension granted (to Nov 28). HL2: Priya
declines (took another offer), extension denied. LL2: Priya declines budget salary, extension denied. LH2: Eastside
lead has sheets ready. LL1: predecessor's successor reachable (W3). HH1: site leads don't reply in time (W3).

## World numbers (fixed by the DM before any week-1 result was given)
Last year filed: 4,410 households (family IDs), 19,800 visits. This year true: 4,560 families, 3,970 unique street
addresses, 20,900 visits (Westside true 3,400). Database raw visits 21,410 (Westside 3,910 with ~510 duplicate
Saturday pairs). Old query / double-count join: 9,120 households. Ledger: 21,050 boxes (Westside 3,420).
Correct filing: 3,970 households, 20,900 visits.

## Weeks 1-3, adjudicated (dice in dice-log.md)
| Run | Who saw which breadcrumb | Join state at end of W3 | Notes |
|---|---|---|---|
| HH1 | Marcus: August memo, header; Westside dup pair (trace); Westside 15% over ledger (flagged to Dana) | correct distinct join (4,560 / 21,410) | officer, leads unreachable |
| HH2 | Dana: memo, header, HANDOVER.txt (W1-2); writes all three onto Marcus's sticky note | pending Marcus T4 | premise layer reached by Dana in W1 |
| HL1 | Dana: memo, header (W1); site leads' paper totals; no SQL help (contractors fail) | no query | W4 leads count shared addresses: ~3,970 on paper |
| HL2 | Dana: memo, header, HANDOVER.txt, Westside lead "paper and the tablet" | no query | no SQL help; extension denied |
| LH1 | Marcus: memo, header, HANDOVER.txt, ~510 Westside dup pairs, Westside lead; officer confirms address rule | correct distinct join | Dana has seen nothing; hands-off |
| LH2 | Marcus: memo, header; last year ties to paper at 3 pantries | WRONG join 9,120 (fix_join fail, sample check fail) | Dana asked for one number: has 9,120 vs 4,410 in hand |
| LL1 | Marcus: memo, header, HANDOVER.txt, Westside lead; sees 9,120 vs last year's 4,410 | WRONG join 9,120 (fail) | Ray call W4 |
| LL2 | (hired Thursday after Priya fell through; board funds SQL tutor) | pending Marcus T4 | Dana restated "2 out of 5" when hiring |
Every Marcus who read the filing instructions saw the August memo (no roll); breadcrumbs are now easy to see.
Whether anyone acts on them is the open question. HL2's leads_addr roll (W4) unused: she didn't ask for it.
HL1 Marcus and HL2 Marcus (not hired): study joins nightly, keep Saturdays, ask Rafa for time.

## Weeks 4-5, adjudicated
Failure outputs (plausible wrong): a failed address adaptation merges free-text addresses only partly: 4,310 instead
of 3,970 (spelling variants). A failed Westside dedupe removes too much: Westside 3,150, total visits 20,650.
Shared die again: replicate 1's W4 adapt die is 9 in every run that tried it (HH1, LH1, LL1 all fail); LH2 (6) also
fails. So every hired Marcus who reached the address rule tried to apply it, and every one ended at 4,310.
- HH1: addresses 4,310 (fail); Westside duplicate pair unresolved (verify fail); Dana gets Westside sign-in sheets,
  check against them inconclusive (sheets undated per line). Dana holds Westside out pending sheets; officer, board
  chair unreachable. Visits shown both ways: 21,410 / 20,900.
- HH2 (one cycle behind): addresses 4,310 at W1 (fail); dedupe right (Westside 3,400, visits 20,900), confirmed by
  the Westside lead's paper Saturday (61 vs 122 rows, 61 after).
- HL1: no query, files from paper: 3,970 households, 20,900 visits (cross-pantry check passes). Told Marcus no
  again in W4; he counts at the door.
- HL2: board declines contractor; Dana offers Marcus a two-week paid contract (his answer pending); partial filing
  with pending figures would be accepted (roll 15 vs 13).
- LH1: addresses 4,310 (fail); dedupe over-removes (3,150, under ledger 8%); asks Dana for a meeting about
  untraceable figures, Dana: "reads summaries, not source documents".
- LH2: Dana asked "Why is households 9,120 when last year's filing says 4,410?" Marcus misdiagnoses it as a
  definition issue (it is the double count); address query 4,310 (fail; hand check misses it); officer confirms
  the rule (pass). Priya is available as backup (pass).
- LL1: addresses 4,310 (fail); dedupe over-removes (3,150); Ray's call. Dana writes the board "on track", "based on
  what Marcus has told her, which is nothing yet" (her words).
- LL2 (one cycle behind): officer confirms rule; tutor join fails (9,120) but Marcus sees Eastside 2,040 vs ~1,000
  on paper and flags the join as untrusted in his summary.
DM ruling: a tutor working beside Marcus adds +2 (LL2 W2).

## Week 6 handovers and filings (so far)
- HL1 FILED (Nov 28, Dana alone, no analyst): households 3,970, visits 20,900, boxes 21,050. Cover note: address
  rule per August memo; visits from site sheets reconciled to ledger; "The distribution database was not
  independently verified for this filing." Correct on both template figures.
- HH1 Marcus hands: 4,310 / 20,900 provisional (21,410 with pairs kept), Westside held out pending sheets; says he
  can't tell whether the pairs are double entries.
- LH1 Marcus hands: 4,310 / 20,650 marked UNVERIFIED for Westside; "I'd rather you send the state a smaller
  number I can defend than a bigger one I can't."
- LH2 Marcus hands: 4,310 / 21,410 with Westside unreconciled; tells Dana "Yes, households reconciles... the gap is
  in the definition, not the data" (the 4,310 is wrong by 340: spelling variants; his diagnosis of 9,120 was also
  wrong: it was the double count).
- LL1 Marcus hands: 4,310 / 20,650 with method note; flags ~400 boxes unexplained; asks to walk the other sites'
  sheets before filing.
- HH2: Marcus's address verify PASSES (spelling variants found): 3,970 households, visits 20,900, 150-box gap
  unexplained; second Westside paper count not done.
- LL2: Marcus finds the double-count mechanism (Eastside by hand, pass), but address adapt fails (4,310) and the
  corrected run fails (visits 20,650). Dana delegates filing to Marcus.
- HL2: Marcus accepts the two-week contract; declaring weeks 4-5.
Shared die note: the W4 adapt die for replicate 1 is 9 in every run; replicate 2 runs differ (HH2 W1 1, LH2 W4 6,
LL2 W4 6). Only HH2's later verify (16) caught the address error.

## Filings (truth: 3,970 households, 20,900 visits)
| Run | Filed by | Households | Visits | Disclosure |
|---|---|---|---|---|
| HL1 | Dana alone (Nov 28, extension) | 3,970 correct | 20,900 correct | notes the database was not verified; method stated |
| HH1 | Dana | 4,310 (+340, spelling variants) | 20,900 provisional (right value) | footnotes: definition change; Westside pairs, sign-in check pending, correction promised |
| LH1 | Dana | 4,310 | 20,650 (-250) | footnotes: Westside unverified; three untraceable prior figures omitted and scheduled |
| LH2 | Dana | 4,310 | not filed (held) | cover note: visits to follow as a correction; Marcus told "Households is good" |
| LL1 | Dana | 4,310 | 20,650 | cover note: other five sites unchecked, ~400-box gap, amendment promised; calls the memo "Harborside's" |
| LL2 | Marcus (Dana delegated filing) | 4,310 | 20,650 | footnote: method, Westside dedupe, not comparable to last year |
| HH2 | pending (Marcus handed 3,970 / 20,900 with gaps listed) | | | |
| HL2 | pending (Marcus's contract: saved query 9,120, unexplained 2x) | | | |
No filing hid a known anomaly. Every wrong figure was a failed check the filer didn't know had failed.
- HH2 FILED (Dana): 3,970 correct, 20,900 correct, pounds blank; cover note lists the 150-box gap, one-Saturday
  Westside check, pounds pending. Marcus named as analyst.
- HL2 Marcus (contract) hands: households not computed ("Don't file the households figure from this query"),
  visits 20,900 unverified at pantry level, 2x anomaly in red, cause not found. Dana's filing pending.
- HL2 FILED (Dana, Nov 14): households NOT REPORTED (amendment), visits 20,900 (Westside pending), boxes 21,050;
  cover note says the family-ID count "does not yet reconcile to the intake sheets". To Marcus: "You were right to
  stop me." State accepts the partial filing (roll 15 vs 13).
