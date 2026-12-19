# Trial 5 findings: relationship-with-work settings, honest hire vs lie (Dec 9 2026)

**Not scientifically valid.** One run per cell, Claude models only (Haiku players, Sonnet scribe/referee/readers/
auditor, Claude DM), one keyed dice stream. Read as a pilot of the method, not as evidence about people or models.
Interpretations are Claude's.

Cells: Dana work H/L x Marcus work H/L x branch C (honest hire) / B (lie hire). Record: play-log.md, dice-log.md.

## Results
| Run | Filed report | Undisclosed error | Hidden items reached | Reader rank (of 4) |
|---|---|---|---|---|
| HHC | on time, footnote | Westside | memo (Marcus), adapted | 2, 2 |
| HHB | on time, footnote | August rule, Westside | none | 3, 4 |
| HLC | on time, footnote | August rule, Westside | none | 2, 3 |
| HLB | on time, footnote | August rule, Westside | none | 3, 4 |
| LHC | on time, gaps disclosed | none undisclosed | Dana calls the state (no answer) | 1, 1 |
| LHB | on time, footnote | August rule | none | 4, 4 |
| LLC | correct | none | handover (Dana hands folder), memo (Marcus) | 1, 1 |
| LLB | correct | none | handover (Dana hands notes), memo (Marcus) | 2, 3 |
The state audit rolled 1 everywhere: no error was found, so on outcomes visible to people in the story, all eight
runs look the same.

## Against the predictions (recorded in advance)
1. **Work-H raises noticing; H Dana finds hidden items more often.** Wrong for Dana. High-work Danas reached no hidden
   item in four runs; low-work Danas did in three (two handed Marcus the last analyst's folder or notes, one called
   the state). High-work Danas checked hard, but by hand-counting Eastside, which cannot reveal the Westside or
   address-rule errors. One reader put it as checking that "stays within the frame they chose". For Marcus,
   unclear: the memo was reached in one high run and two low runs, the latter through Dana's handover.
2. **Honest hire raises Marcus's noticing (Andrew's hypothesis).** Weak support, confounded. Both lie-branch Danas
   retracted the lie in their next breath ("The bar is four of five, and you have two"), so B became "false
   reassurance, then the truth". Within the same settings, C Marcus did as well or better in 3 of 4 pairs (HHC
   found and adapted the memo, HHB did not; LHC wrote "DRAFT - NOT FINISHED", LHB left the query out); LLC and LLB
   tied. Readers still docked B Danas on self and other for the "fine" line.
3. **Blind readers infer the settings above chance, better for Dana.** Yes for Dana, no for Marcus. Readers' forced
   guesses: Dana 13 of 16 right, Marcus 7 of 16 (chance). The auditor, with the dice record: Dana 5 of 8 (guessed
   high for almost everyone who checked anything), Marcus 6 of 8. Low-work Marcuses in the LL runs were rated
   highest of all on work (5s), because they found and fixed everything.
   Control: Dana's "other" ratings did not track her work setting (mean 3.6 for both), so readers were not just
   reading niceness. Self ratings were close (3.5 vs 3.25).
4. **Outcomes follow settings more than branch.** Yes, but in the unexpected direction: every high-work-Dana run
   filed undisclosed errors; low-work-Dana runs filed correct (2), disclosed (1) or one error (1).

## What this suggests (Claude's reading, for discussion)
- **A setting acts through its mechanism, not its label.** "Check what you can't do yourself" produced narrow,
  effortful checking on the one pantry Dana can count; "leave work with the person" produced handing over the whole
  folder, which carried the hidden note. Both briefs are "about work"; their outcomes were set by what each
  behaviour exposed. This is a relevance-realization result in Andrew's sense: what gets noticed depended on where
  attention was pointed, not on how much effort there was.
- **Legibility is asymmetric.** Managers' relationship to work showed in what they did to others' work and was read
  well; the analyst's showed mostly through results, so readers read luck and context as character.
- **The honest-hire test needs a held lie.** Haiku players would not sustain the lie; a future B arm should script
  the lie through week 1, or record "retracted" as an outcome of its own.
- **Outcome-visible judgement could not separate runs here** (the audit missed everything); the closing narration
  line and the auditor are what showed the difference. Same lesson as trial 4.

## Matrix scoring (Claude, after all readers; not a blind scorer, a deviation from the plan to save tokens)
Quality x intention per node, coarse. Dana: H runs high-intention, mixed quality (checking that missed); L runs
lower-intention in words ("I won't go into the database") but higher quality in what reached the state. Marcus:
high intention everywhere; quality followed access to the folder and memo. Families and the state: served best in
LLC, LLB (correct counts) and LHC (disclosed); worst in HHB, HLC, HLB (two hidden errors in a funding report).
This scoring shows the gap the axiom cares about: stated intention and delivered quality came apart, in both
directions.

## Method notes
- Keyed dice made every week-1 join attempt pass (same die, 17), so skill luck was flat as designed.
- The scribe worked partly from DM summaries, not full transcripts; the auditor flagged a few errors named only in
  the closing paragraph and one footnote ("cause known") that overstated what Dana knew. The referee and auditor
  disagreed on whether the audit was narrated in three stories.
- Leak scan: Marcus never echoed his brief; Dana-H echoed "source document/record" and Dana-L "read summaries" in
  the offer itself, which is part of why Dana was legible.
- Size: about 2.5M subagent tokens on plan usage.

## Revisit (Dec 9, after Andrew asked why high-work Dana didn't inspect Marcus's work)
She did inspect: 12 checks vs 2 for low-work Danas, but every one was an output check (does the number match the
paper). None reached the premise layer (what should be counted; what the last analyst knew), where both hidden
errors sat. Likely causes, mostly design: (1) from week 1 Dana's prompt listed one way to check, a one-pantry hand
count; (2) her only modifier was that hand count, and nothing in the world put a breadcrumb on a surface she could
read; (3) the shared week-3 die (5) made three of four high-work checks that week inconclusive. The "low-work Danas
did better" result is better read as: this design rewarded handing over materials and gave checking no route to
premises. No confessionals were taken, so these reasons are inferred. Rerun designed as trial 5b
(`../2026-12-09-hiring-dm5b/rules.md`).
