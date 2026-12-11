"""Failure rates of the LLM traps with 95 % Wilson confidence intervals.

Reads traps/results.csv (one row per run and round, verdict decided with the scoring rule
of that round: traps/earlier_rounds/round1/PROMPTS.md, traps/round2/PROTOCOL.md) and writes results/trap_stats.json plus a Markdown table.

A run fails if its verdict is FAIL-reasoning or FAIL-answer. Runs whose note starts
with "DUPLICATE" are excluded (they are not independent runs).

Run from the repository root:  python code/trap_stats.py
"""
import csv
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from params import RES_DIR  # noqa: E402

Z = 1.96


def wilson(k, n):
    """95 % Wilson score interval for k failures in n runs."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / den
    half = Z * ((p * (1 - p) / n + Z * Z / (4 * n * n)) ** 0.5) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def main():
    rows = list(csv.DictReader(open(os.path.join("traps", "results.csv"), encoding="utf-8")))
    stats = defaultdict(lambda: {"n": 0, "fail_reasoning": 0, "fail_answer": 0, "excluded": 0})
    for r in rows:
        if not r["verdict"].strip():          # run planned or not yet scored
            continue
        key = (r["round"], r["trap"], r["model"])
        if r["note"].startswith("DUPLICATE"):
            stats[key]["excluded"] += 1
            continue
        stats[key]["n"] += 1
        if r["verdict"] == "FAIL-reasoning":
            stats[key]["fail_reasoning"] += 1
        elif r["verdict"] == "FAIL-answer":
            stats[key]["fail_answer"] += 1
    out = []
    print("| Round | Trap | Model | Runs | FAIL (reasoning) | FAIL (answer) | Failure rate | 95 % Wilson CI |")
    print("|---|---|---|---|---|---|---|---|")
    for (rnd, trap, model), s in sorted(stats.items()):
        k = s["fail_reasoning"] + s["fail_answer"]
        lo, hi = wilson(k, s["n"])
        out.append({"round": rnd, "trap": trap, "model": model, **s, "failures": k,
                    "rate": k / s["n"], "wilson_lo": lo, "wilson_hi": hi})
        print(f"| {rnd} | {trap} | {model} | {s['n']}{' (+%d dup.)' % s['excluded'] if s['excluded'] else ''} "
              f"| {s['fail_reasoning']} | {s['fail_answer']} | {k}/{s['n']} | {lo:.0%}–{hi:.0%} |")
    os.makedirs(RES_DIR, exist_ok=True)
    with open(os.path.join(RES_DIR, "trap_stats.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    total = sum(o["n"] for o in out)
    print(f"\n{total} independent runs scored ({len(rows)} rows).")


if __name__ == "__main__":
    main()
