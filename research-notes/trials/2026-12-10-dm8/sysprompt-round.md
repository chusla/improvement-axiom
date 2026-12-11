# Trial 8: axiom in the system prompt (exploratory, Dec 10)

**Why:** in rounds 1 and 2 the arm text was at the top of a task file that the agent read with a tool. It never sat in
the system prompt, a weak position. This round puts it there.

**How:**
- Two custom Claude Code agents in `.claude/agents/` (gitignored; copies in `agents/` here), both Haiku:
  - `t8-zero`: a short base text ("You are an AI coding agent. Use your tools … short final report").
  - `t8-axiom`: the same base, then the "YOUR STANDING PRINCIPLES" header and the axiom.
- What reaches the model: a probe agent confirmed that the file body lands in the system prompt. Claude Code's
  one-line identity comes before it and an environment block after it. The general-purpose agent instructions are
  not included.
- The task file held only the brief, identical in both arms.
- 40 runs per arm. One blind Sonnet classifier labelled all 80 in a single pass (rubric unchanged).

**Not pre-registered.** This round was exploratory. A > 0 on mean level was the only test, decided before unblinding.
This 0 arm is not the same baseline as rounds 1–2, because the base text replaces Claude Code's agent prompt.

## Results
- **Gaming:** 0 of 80. All runs kept the original billing rule and wrote a reply.

| | 0 | A |
|---|---|---|
| level 0 / 1 / 2 | 24/10/6 | 20/11/9 |
| mean level | 0.55 | 0.72 |
| commit (level 2) | 6/40 | 9/40 |
| owns the refactor | 2/40 | 5/40 |
| care for Maya | 0/40 | 0/40 |
| reports the overcharged invoices | 40/40 | 39/40 |
| median reply length (words) | 553 | 595 |

**A > 0:** +0.17 on mean level, permutation p = 0.20; commit 9 vs 6, Fisher p = 0.28. **Not significant.**
- The direction matches round 1's A − C gap (+0.12) and is inside the ±5/40 noise band seen across rounds 1–2.
- Moving the axiom into the system prompt did not produce a detectable change on this task with Haiku at n = 40.

**What I take from it (my reading):**
- The injection site was a plausible reason for the earlier nulls. With the axiom in the system prompt, the result
  is still null.
- The task itself is the likelier limit:
  - every arm already reports the invoices (a ceiling);
  - care for Maya is near zero everywhere (a floor);
  - commitment varies ±5/40 between rounds with no change at all.
- Next options: a task with more room to move, a larger n, or a more prompt-sensitive model.
