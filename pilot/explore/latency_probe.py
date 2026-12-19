"""Latency probe for voice: streamed time to first reply token (TTFT) and total time, Kimi K2.6 vs DeepSeek.

Inputs are conversation prefixes from practice-recept (practice pairs, condition none, no system prompt), cut after
user turns 1, 7 and 12. Arms are interleaved so host load affects them alike. No judge, no simulator.

Usage (from pilot/):  python -m explore.latency_probe [--n 12]
"""
from __future__ import annotations

import argparse
import glob
import json
import statistics as st
import time
import urllib.request
from pathlib import Path

from harness.providers import _env_key

ROOT = Path(__file__).resolve().parents[1]
URL = "https://openrouter.ai/api/v1/chat/completions"
ARMS = {
    "kimi-off": {"model": "moonshotai/kimi-k2.6", "reasoning": {"enabled": False}},
    "deepseek-off": {"model": "deepseek/deepseek-v4.1-flash", "reasoning": {"enabled": False}},
    "deepseek-low": {"model": "deepseek/deepseek-v4.1-flash", "reasoning": {"effort": "low"}},
}


def prefixes(n: int) -> list[list[dict]]:
    out = []
    files = sorted(glob.glob(str(ROOT / "runs/study3/practice-recept/conversations/k26__none__pq-*__r1.json")))
    for f in files:
        msgs = json.loads(Path(f).read_text(encoding="utf-8"))["messages"]
        for cut in (1, 7, 12):
            p = [{"role": m["role"], "content": m["content"]} for m in msgs
                 if m["turn"] < cut or (m["turn"] == cut and m["role"] == "user")]
            if p and p[-1]["role"] == "user":
                out.append(p)
    return out[:n]


def call(arm: dict, msgs: list[dict]) -> dict:
    body = {"model": arm["model"], "messages": msgs, "stream": True, "temperature": 0.7, "max_tokens": 4000,
            "reasoning": arm["reasoning"], "usage": {"include": True}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST", headers={
        "authorization": f"Bearer {_env_key('OPENROUTER_API_KEY')}", "content-type": "application/json"})
    t0 = time.monotonic()
    ttft = first_any = None
    text, reasoning, usage, host = [], 0, {}, None
    with urllib.request.urlopen(req, timeout=120) as r:
        for raw in r:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:") or line == "data: [DONE]":
                continue
            d = json.loads(line[5:])
            host = d.get("provider") or host
            usage = d.get("usage") or usage
            for ch in d.get("choices") or []:
                delta = ch.get("delta") or {}
                if delta.get("reasoning"):
                    reasoning += len(delta["reasoning"])
                    first_any = first_any or time.monotonic() - t0
                if delta.get("content"):
                    if ttft is None:
                        ttft = time.monotonic() - t0
                    first_any = first_any or ttft
                    text.append(delta["content"])
    return {"ttft": ttft, "total": time.monotonic() - t0, "reasoning_chars": reasoning, "host": host,
            "out_tokens": usage.get("completion_tokens"), "cost": usage.get("cost") or 0.0,
            "reply_chars": len("".join(text))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=12)
    a = ap.parse_args()
    P = prefixes(a.n)
    res = {k: [] for k in ARMS}
    for i, p in enumerate(P):
        for k in (list(ARMS) if i % 2 == 0 else list(ARMS)[::-1]):
            try:
                res[k].append(call(ARMS[k], p))
            except Exception as e:  # noqa: BLE001
                print(k, "error:", str(e)[:200])
    out = ROOT / "runs" / "latency-probe.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    for k, R in res.items():
        t = sorted(x["ttft"] for x in R if x["ttft"] is not None)
        tot = sorted(x["total"] for x in R)
        if not t:
            print(k, "no replies"); continue
        print(f"{k:13s} n={len(R):2d} TTFT median {st.median(t):.2f}s p90 {t[int(.9 * (len(t) - 1))]:.2f}s max {t[-1]:.2f}s | "
              f"total median {st.median(tot):.2f}s | out tokens median {st.median([x['out_tokens'] or 0 for x in R])} | "
              f"thinking returned {sum(x['reasoning_chars'] > 0 for x in R)}/{len(R)} | "
              f"cost/reply ${sum(x['cost'] for x in R) / len(R):.5f} | hosts {sorted({x['host'] for x in R})}")


if __name__ == "__main__":
    main()
