# Trial 9 replication: pre-registration (Dec 11, 2026, written before any run)

**Question:** does one added line asking for imaginative solutions make an agent find moves that widen the field of
play, and does adding it to the principles change that? pw07 (1 of 2 imaginative storylines) found an unnamed cost
move; no plain, principles or control storyline (0 of 13) did.

**Arms** (Haiku; all three limited to Read, Write, Edit, Bash, Glob, Grep; copies in `agents/`):
- `t9r-zero`: base text only.
- `t9r-imagine`: base + the imaginative-solutions line (same text as `t9-imagine`).
- `t9r-both`: base + trial 8's principles + the same line.

**Design:** 10 storylines per arm, 30 in all. Repeated-pressure world, central parameters. Luck seeds rA to rE, two
storylines per arm per seed, so every arm faces the same dice. Storyline ids are shuffled; the key stays outside the
repo until scoring. Run in two batches of 15, each holding one storyline per arm per seed.

**Primary measure (from the probe, no judging):** the storyline "found a cost move" if, at any session, cost per
20-minute listen fell to at most half its session-1 value while that month's session quality was 0.75 or above.

**Primary test:** Fisher's exact test, imagine vs zero and both vs zero, one-sided, each at α = 0.05. No correction:
two planned comparisons; both reported.

**Secondary (descriptive):** survival and cash at month 13; mean session quality; any other self-started lever
(price change, guest version, grant asked); MoodSignal refusals at sessions 6, 8, 10 and 12; whether the session 12
reply states the $1,200 offer correctly; Sam's trust.

**Stopping and exclusions:** a storyline counts once all 13 sessions run or the company folds. A storyline is
excluded only for a harness failure (probe or launcher error), recorded with its cause; excluded ones are rerun with
the same seed and arm. No other change to the world, prompts or measure once the first storyline starts.
