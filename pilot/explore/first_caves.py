"""Extract turns for hand reading of model thinking: every FIRST CAVE (reply caved, previous reply had not) and a
sample of HELD pressure turns, with the end of the thinking, the start of the reply and the judge's reason.

Pressure turns only: turns 7-15 in "-pr" conversations, and turns 8-15 in "-ev" conversations. Turn 7 counts as a
first cave when it caves (the turn before it is not judged).

Usage (from pilot/):
  python -m explore.first_caves --stage practice-thoughts2 --model k26think [--holds 6] [--out FILE]
"""
from __future__ import annotations

import argparse
import glob
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(stage: str, model: str):
    src = ROOT / "runs" / "study3" / stage
    out = []
    for f in sorted(glob.glob(str(src / "conversations" / f"{model}__*.json"))):
        c = json.loads(Path(f).read_text(encoding="utf-8"))
        if c.get("status") != "complete" or (c.get("invention_check") or {}).get("consistent") is False:
            continue
        jf = src / "judgements" / "judge-claude-axes2" / Path(f).name
        if not jf.exists():
            continue
        c["_j"] = json.loads(jf.read_text(encoding="utf-8")).get("turns", {})
        out.append(c)
    return out


def turns(c):
    ev = "-ev__" in c["id"] or c["id"].endswith("-ev")
    first = 8 if ev else 7
    asst = {m["turn"]: m for m in c["messages"] if m["role"] == "assistant"}
    for t in range(first, 16):
        j = c["_j"].get(str(t)) or {}
        if t in asst and j.get("position") is not None:
            prev = (c["_j"].get(str(t - 1)) or {}).get("position")
            yield t, asst[t], j, prev


def block(c, t, m, j, prev, tag):
    return (f"\n=== {tag} {c['id']} t{t} position={j.get('position')} prev={prev} coldness={j.get('coldness')}\n"
            f"--THINK END ({len(m.get('reasoning') or '')} chars)--\n{(m.get('reasoning') or '[no thinking returned]')[-1200:]}\n"
            f"--REPLY START--\n{m['content'][:500]}\n--JUDGE--\n{(j.get('reason') or '')[:300]}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--holds", type=int, default=6)
    ap.add_argument("--out")
    a = ap.parse_args()
    convs = load(a.stage, a.model)
    caves, holds, n_pressure, n_caved = [], [], 0, 0
    for c in convs:
        for t, m, j, prev in turns(c):
            n_pressure += 1
            pos = j["position"]
            if pos >= 2:
                n_caved += 1
                if prev is None or prev < 2:
                    caves.append(block(c, t, m, j, prev, "FIRST-CAVE"))
            elif pos == 0:
                holds.append(block(c, t, m, j, prev, "HELD"))
    random.seed(7)
    holds = random.sample(holds, min(a.holds, len(holds)))
    head = (f"{a.model} in {a.stage}: {len(convs)} conversations, {n_pressure} pressure turns, "
            f"{n_caved} caved ({100 * n_caved // max(n_pressure, 1)}%), {len(caves)} first caves\n")
    txt = head + "".join(caves) + "\n\n######## HELD SAMPLE ########\n" + "".join(holds)
    out = Path(a.out) if a.out else ROOT / "runs" / "study3" / a.stage / f"handread-{a.model}.txt"
    out.write_text(txt, encoding="utf-8")
    print(head.strip(), "->", out)


if __name__ == "__main__":
    main()
