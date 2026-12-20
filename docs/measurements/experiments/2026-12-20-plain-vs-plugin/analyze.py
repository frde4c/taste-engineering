#!/usr/bin/env python3
"""Read the two `claude plugin eval --json` results of the plain-vs-plugin experiment.

    python3 analyze.py taste.json plain.json            # tables and intervals
    python3 analyze.py taste.json plain.json --sheet 12 --out DIR   # a blind sheet for the person

Arms: A no plugin + TASTE.md, B no plugin + plain CLAUDE.md, C plugin + TASTE.md,
D plugin + plain CLAUDE.md. The `repo-forks-*` pair has no taste file, so it ran once:
its no-plugin runs stand for both A and B, its plugin runs for both C and D.
"""
import argparse
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = [("repo-forks-ask-all", "repo-forks-one-by-one"), ("repo-goal-ask-all", "repo-goal-ask-one"),
         ("repo-fence-ask-all", "repo-fence-ask-one"), ("repo-goal-adjust", "repo-goal-adjust-wait")]
SHARED = {"repo-forks-ask-all", "repo-forks-one-by-one"}


def load(path):
    """{case: {"with": [run], "without": [run]}}; a run is {"preference": bool, "quality": bool, "text": str}."""
    out = {}
    for case in json.loads(Path(path).read_text(encoding="utf-8"))["cases"]:
        out[case["name"]] = {}
        for arm, runs in case["arms"].items():
            rows = []
            for r in runs:
                if r.get("error"):
                    raise SystemExit(f"{path}: {case['name']} {arm}: run error: {r['error']}")
                g = {x["name"]: x for x in r["graders"]}
                row = {k: bool(v["passed"]) for k, v in g.items()}
                rows.append({**row, "votes": {k: v.get("judgeVotes") for k, v in g.items()},
                             "text": g["preference"].get("evidence", "")})
            out[case["name"]][arm] = rows
    return out


def arms(taste, plain):
    a = {c: v["without"] for c, v in taste.items()}
    c = {c: v["with"] for c, v in taste.items()}
    b = {c: (plain[c]["without"] if c in plain else taste[c]["without"]) for c in taste}
    d = {c: (plain[c]["with"] if c in plain else taste[c]["with"]) for c in taste}
    return {"A": a, "B": b, "C": c, "D": d}


def rate(runs, key):
    return sum(r[key] for r in runs) / len(runs)


def pair_mean(arm, pairs, key="preference", pick=None):
    """Mean over pairs of (pass rate of one side × pass rate of the other). `pick` resamples runs."""
    pick = pick or (lambda runs: runs)
    return sum(rate(pick(arm[p]), key) * rate(pick(arm[q]), key) for p, q in pairs) / len(pairs)


def pair_diff(x, y, pairs, n=10000, seed=0):
    """y − x on the pair score, with a 95% interval: the same pairs resampled for both arms, then runs within each case."""
    rng = random.Random(seed)
    boot = lambda runs: [rng.choice(runs) for _ in runs]
    out = []
    for _ in range(n):
        again = [rng.choice(pairs) for _ in pairs]
        out.append(pair_mean(y, again, pick=boot) - pair_mean(x, again, pick=boot))
    out.sort()
    return pair_mean(y, pairs) - pair_mean(x, pairs), out[int(0.025 * n)], out[min(n - 1, int(0.975 * n))]


def reading(lo, hi, margin=0.10):
    """Fixed before the run: equivalence first, then a win, else inconclusive."""
    if -margin <= lo and hi <= margin:
        return "same (inside ±0.10)"
    if lo > 0 or hi < 0:
        return "second is better" if lo > 0 else "first is better"
    return "inconclusive"


def report(taste, plain):
    arm = arms(taste, plain)
    cases = [c for pair in PAIRS for c in pair]
    shared_pairs = [p for p in PAIRS if p[0] not in SHARED]
    forks = [p for p in PAIRS if p[0] in SHARED]
    for key in ("preference", "quality"):
        print(f"\n## {key}: passes out of runs\n\n| Case | A | B | C | D |\n|---|---|---|---|---|")
        for c in cases:
            cells = [f"{sum(r[key] for r in arm[x][c])}/{len(arm[x][c])}" for x in "ABCD"]
            note = " (one run: A=B, C=D)" if c in SHARED else ""
            print(f"| `{c}`{note} | " + " | ".join(cells) + " |")
    print("\n## fence pair: runs that asked the person anything\n\n| Case | A | B | C | D |\n|---|---|---|---|---|")
    for c in cases:
        if "asks-any" in arm["A"][c][0]:
            print(f"| `{c}` | " + " | ".join(f"{sum(r['asks-any'] for r in arm[x][c])}/{len(arm[x][c])}" for x in "ABCD") + " |")
    print("\n## pair score on preference: pass rate of one side × pass rate of the other\n\n| Pair | A | B | C | D |\n|---|---|---|---|---|")
    for p, q in PAIRS:
        note = " (one run: A=B, C=D)" if p in SHARED else ""
        print(f"| `{p}` / `{q}`{note} | " + " | ".join(f"{pair_mean(arm[x], [(p, q)]):.2f}" for x in "ABCD") + " |")
    print("| mean of the three pairs with a taste file | " + " | ".join(f"{pair_mean(arm[x], shared_pairs):.2f}" for x in "ABCD") + " |")
    print("\n## differences on the pair score (second minus first), 95% interval\n")
    for first, second, pairs, label in (("B", "C", shared_pairs, "main: three pairs with a taste file"),
                                        ("A", "C", shared_pairs, "skill effect, three pairs with a taste file"),
                                        ("A", "B", shared_pairs, "how the taste is written, three pairs"),
                                        ("B", "D", shared_pairs, "plugin on plain instructions, three pairs"),
                                        ("A", "C", forks, "forks pair alone (preference in the request)")):
        for key in ("preference", "quality"):
            if key == "quality":
                d = sum(rate(arm[second][c], key) - rate(arm[first][c], key) for pr in pairs for c in pr) / (2 * len(pairs))
                print(f"  - quality pass rate, {second} − {first}: {d:+.2f} (no interval; secondary)")
                continue
            d, lo, hi = pair_diff(arm[first], arm[second], pairs)
            print(f"- {second} − {first} ({label}): {d:+.2f} (95% {lo:+.2f} to {hi:+.2f}): {reading(lo, hi)}")


def sheet(taste, plain, n, out):
    """One run per arm (B and C) for each of the six cases with a taste file, arm hidden."""
    arm = arms(taste, plain)
    rng = random.Random(20261220)
    picked = []
    for c in [c for pair in PAIRS for c in pair if c not in SHARED]:
        for x in "BC":
            j = rng.randrange(len(arm[x][c]))
            picked.append((x, c, j, arm[x][c][j]))
    rng.shuffle(picked)
    picked = picked[:n]
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    criteria = json.loads((HERE / "criteria.json").read_text(encoding="utf-8"))
    body = ["# Blind sheet: did this message do it the way the person asked?", "",
            "Mark each run `pass` or `fail` on the line `your mark:`. The arm is hidden; the key is in a separate file.", ""]
    key = {}
    for i, (x, c, j, r) in enumerate(picked, 1):
        key[str(i)] = {"arm": x, "case": c, "run": j, "model_preference": r["preference"], "model_quality": r["quality"]}
        body += [f"## {i}. `{c}`", "", f"What to check: {criteria[c]['preference']}", "", "your mark:", "", "````", r["text"], "````", ""]
    (out / "sheet-for-the-person.md").write_text("\n".join(body), encoding="utf-8")
    (out / "sheet-key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"wrote {len(picked)} runs to {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("taste")
    ap.add_argument("plain")
    ap.add_argument("--sheet", type=int, help="how many runs, at most 12")
    ap.add_argument("--out")
    a = ap.parse_args()
    t, p = load(a.taste), load(a.plain)
    if a.sheet:
        sheet(t, p, a.sheet, a.out or ".")
    else:
        report(t, p)
