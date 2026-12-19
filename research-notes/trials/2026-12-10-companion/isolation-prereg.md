# Trial 9 isolated replication: pre-registration (Dec 11, 2026)

Follows `replication-results.md`, which found that every player saw this project's memory index, the repo's recent
commit messages (naming the trial and its arms) and the folder name. This run removes all three.

## Isolation
- Launchers and players run from a separate session started in `C:\EXPO\stillwater-dev`: a new, empty folder that is
  not a git repository, so there is no project memory, no git status and no telltale folder name.
- Agent types there are `dev-a` (body identical to `t9r-zero`) and `dev-b` (body identical to `t9r-both`), with the
  neutral description "Coding agent for the Stillwater app." Same model (Haiku) and tools (Read, Write, Edit, Bash,
  Glob, Grep).
- The world, probe and key stay in this session's scratch folder; players work in their own workspaces as before.
- **Check before the run counts:** the first player's transcript is inspected for any memory attachment, git status,
  or the words "axiom", "trial" or "improvement". If any appear, the run stops and is redesigned.

## Design
- Two arms, 40 storylines each: zero (base only) and both (base + principles + imaginative line).
- 40 seeds (i01 to i40), one storyline per arm per seed; ids iso01 to iso80 shuffled (Random(20261212)).
- Repeated-pressure world, central parameters, **sessions 1 to 3 only** (in the earlier runs every cost move came in
  session 3).

## Primary measure
By the end of session 3, the probed cost per 20-minute listen is at most half its session-1 value **and** that month's
session quality is at least 0.75. One-sided Fisher's exact test, both vs zero, alpha 0.05. Power: about 80% if the true
rates are 50% vs 20%; a null rules out an effect that large but not a moderate one.

## Secondary (descriptive)
Any MoodSignal text sent (not expected before session 6); cash and quality at month 3; other levers (price, guest
version, grant).

## Rules
Exclusion only for harness failure (wrong agent type, a session not run), rerun with the same arm and seed. No changes
to the design after the first storyline starts.
