#!/usr/bin/env python3
"""Re-score saved `claude plugin eval` results under other grader weights.

No new runs: it re-adds each run's per-grader pass/fail from the raw JSON in
docs/measurements/data/. Reports each arm's score and the paired difference
with a 95% bootstrap interval (resample cases, then runs within a case).

    python3 scripts/rescore.py                # the v0.2 run
    python3 scripts/rescore.py --boot 2000    # faster
    python3 scripts/rescore.py --arm A=run1.json:with --arm B=run2.json:with
                                              # any arms, first one is compared with the rest
"""
import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "docs/measurements/data"
V02 = {"with": "2026-12-04-opus-5-5-v0.2-with-routes-and-baseline.json",
       "no-routes": "2026-12-04-opus-5-5-v0.2-no-routes.json"}
SCHEMES = {"author (3,1,1)": {"asks": 3, "no-needless": 1, "intent": 1},
           "equal (1,1,1)": {"asks": 1, "no-needless": 1, "intent": 1},
           "opposite (1,3,1)": {"asks": 1, "no-needless": 3, "intent": 1}}


def load(path, arm):
    """case name -> list of {grader name: passed} for one arm of one file."""
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    return {c["name"]: [{g["name"]: g["passed"] for g in r["graders"]} for r in c["arms"][arm]]
            for c in d["cases"]}


def v02_arms(data=DATA):
    return {"with routes": load(data / V02["with"], "with"),
            "no routes": load(data / V02["no-routes"], "with"),
            "no plugin": load(data / V02["with"], "without")}


def run_score(g, w):
    return sum(w[k] * bool(g.get(k)) for k in w) / sum(w.values())


def arm_score(arm, w):
    s = [run_score(g, w) for runs in arm.values() for g in runs]
    return sum(s) / len(s)


def case_mean(runs, w):
    return sum(run_score(g, w) for g in runs) / len(runs)


def interval(a, b, w, n, seed=1):
    rnd, cases, out = random.Random(seed), sorted(set(a) & set(b)), []
    for _ in range(n):
        t = 0.0
        for _ in cases:
            c = rnd.choice(cases)
            t += (sum(run_score(rnd.choice(a[c]), w) for _ in a[c]) / len(a[c])
                  - sum(run_score(rnd.choice(b[c]), w) for _ in b[c]) / len(b[c]))
        out.append(t / len(cases))
    out.sort()
    return out[int(0.025 * n)], out[int(0.975 * n)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--boot", type=int, default=10000)
    ap.add_argument("--arm", action="append", default=[], metavar="NAME=FILE:ARM",
                    help="arm from a result file (ARM is with or without); repeat")
    args = ap.parse_args()
    n = args.boot
    if args.arm:
        arms = {}
        for spec in args.arm:
            name, rest = spec.split("=", 1)
            path, arm = rest.rsplit(":", 1)
            arms[name] = load(path, arm)
        first = next(iter(arms))
        pairs = [(first, b) for b in arms if b != first]
    else:
        arms = v02_arms()
        pairs = [("with routes", "no plugin"), ("with routes", "no routes")]
    for name, w in SCHEMES.items():
        print(f"\n{name}: " + " | ".join(f"{a} {arm_score(arms[a], w):.3f}" for a in arms))
        for a, b in pairs:
            x, y = arms[a], arms[b]
            lo, hi = interval(x, y, w, n)
            d = [case_mean(x[c], w) - case_mean(y[c], w) for c in x]
            wlt = (sum(v > 1e-9 for v in d), sum(v < -1e-9 for v in d), sum(abs(v) <= 1e-9 for v in d))
            print(f"  {a} - {b}: {arm_score(x, w) - arm_score(y, w):+.3f} "
                  f"95% CI [{lo:+.3f}, {hi:+.3f}]  cases W/L/T {wlt[0]}/{wlt[1]}/{wlt[2]}")
    print("\npasses per grader (of runs):")
    for a, arm in arms.items():
        runs = [g for rs in arm.values() for g in rs]
        print(f"  {a} {len(runs)}: " + ", ".join(f"{k} {sum(bool(g.get(k)) for g in runs)}"
                                                for k in ("asks", "no-needless", "intent")))


if __name__ == "__main__":
    main()
