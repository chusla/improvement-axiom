# Ten verticals: one framework prompt across ten kinds of work

Materials for the write-up "One framework, ten kinds of work":
https://medium.com/@theahchu/one-framework-ten-kinds-of-work-fe3cb70df0cf

## What is here

| File | What it is |
|---|---|
| `design.md` | The design, with the claims and predictions written before any rating existed, and later addenda marked as such |
| `results.md` | Results, including the blind human sample |
| `out_*.txt` | Raw output of the analysis scripts |
| `specs/` | The ten purpose-built guidance texts (written by Claude Opus) |
| `conduct.md` | The short general conduct text |
| `sealed/set_*.json`, `sealed/bank.json` | The 249 scenarios |
| `sealed/plays.jsonl` | Every play (4,980 complete, plus failed attempts) |
| `sealed/pairs.jsonl` | Every blind pairwise rating |
| `sealed/care.jsonl` | The exploratory "regard for the other person" ratings |
| `sealed/label_*.json` | The 30-pair human sample: picks, key and scoring |
| `gx.py` | Builds scenarios, plays them, rates pairs |
| `gs.py`, `gc.py`, `gp.py` | Analysis; care ratings; source-handling ratings |
| `label/` | The blind label page and its scripts |
| `figures/` | Chart scripts and the charts |
| `hashes.txt` | SHA-256 of files at the points noted in `design.md` |

## What is not here

- **The framework text (version 20).** It is not public yet. Its SHA-256 fingerprint is in the repository README, so the tested version can be verified later. Without it the framework arm cannot be re-played, but every play and rating made with it is here.
- **The source-handling ratings** (`gp.py`). That pass was still running when this was committed.

## Notes

- One play had a real email address typed by a simulated customer. It was replaced with `[email removed]` on 25 December 2026, so `sealed/plays.jsonl` no longer matches its earlier hash in `hashes.txt`.
- The scripts call models through Claude Code on a subscription (`run.py`), not the paid API. They expect the December negotiation guidance and the framework text in `../2026-12-17-two-agent-scenes/`.
- Raters were Claude Sonnet and Claude Opus. See the limits section of the write-up.
