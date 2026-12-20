#!/usr/bin/env python3
"""Read the interview experiment's results.

    python3 analyze.py screen <screen.json> <selected.json>
    python3 analyze.py final <plain.json> <plugin.json> <selected.json> <interviews dir> <recall.json>

`screen` applies the selection rule of the plan to the screening run and writes the chosen
dimensions to <selected.json>. `final` prints every table of the result page.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interview import pole_of  # noqa: E402

HERE = Path(__file__).resolve().parent
ORDER = ["A1", "A2", "A3", "B2", "B3", "B1", "C1", "C3", "C2", "D1", "D2", "D3"]  # flagged candidates last in their category
REPS = (1, 2, 3)
SEED, DRAWS, MARGIN = 20261220, 10000, 0.10


def runs_of(case, arm="without"):
    return [r for r in case["arms"].get(arm, []) if not r.get("error")]


def passed(run, grader):
    return int(next(g["passed"] for g in run["graders"] if g["name"] == grader))


def screen(path, out):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    cases = {c["name"]: c for c in data["cases"]}
    dims = {d["id"]: d for d in json.loads((HERE / "candidates.json").read_text(encoding="utf-8"))["dimensions"]}
    rows, usable = [], {}
    for i in ORDER:
        oa = [passed(r, "preference") for r in runs_of(cases[f"O__{i}__a"])]
        ob = [passed(r, "preference") for r in runs_of(cases[f"O__{i}__b"])]
        n = [(passed(r, "pole_a"), passed(r, "pole_b")) for r in runs_of(cases[f"N__{i}"])]
        both = sum(1 for a, b in n if a and b)
        ok = len(oa) == 2 and len(ob) == 2 and sum(oa) + sum(ob) >= 3 and sum(oa) >= 1 and sum(ob) >= 1 and both == 0
        usable[i] = ok
        rows.append((i, f"{sum(oa)}/{len(oa)}", f"{sum(ob)}/{len(ob)}", f"{sum(a for a, _ in n)}/{len(n)}", f"{sum(b for _, b in n)}/{len(n)}", both, "yes" if ok else "no"))
    chosen = []
    for cat in "ABCD":
        chosen += [i for i in ORDER if i[0] == cat and usable[i]][:2]
    print("| id | O pole a | O pole b | N passes a | N passes b | N runs passing both | usable |\n|---|---|---|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(str(x) for x in r) + " |")
    print("\nchosen:", chosen, f"cost ${data.get('costUsd', 0):.2f}")
    Path(out).write_text(json.dumps({"dimensions": [dims[i] for i in sorted(chosen)]}, indent=2, ensure_ascii=False), encoding="utf-8")


def mean(xs):
    return sum(xs) / len(xs) if xs else 0.0


def pair(a, b):
    return mean(a) * mean(b)


def load(plain, plugin, ids):
    """passes[arm][dim][pole] -> one 0/1 per repetition (N: one per run)."""
    p = {c["name"]: c for c in json.loads(Path(plain).read_text(encoding="utf-8"))["cases"]}
    q = {c["name"]: c for c in json.loads(Path(plugin).read_text(encoding="utf-8"))["cases"]}
    out = {arm: {i: {"a": [], "b": []} for i in ids} for arm in ("N", "O", "B", "P", "P+")}
    missing = []
    for i in ids:
        for r in runs_of(p[f"N__{i}"]):
            out["N"][i]["a"].append(passed(r, "pole_a"))
            out["N"][i]["b"].append(passed(r, "pole_b"))
        for pole in "ab":
            for rep in REPS:
                for arm, src, key in (("O", p, "without"), ("B", p, "without"), ("P", q, "without"), ("P+", q, "with")):
                    name = f"{'P' if arm == 'P+' else arm}__{i}__{pole}__r{rep}"
                    rs = runs_of(src[name], key)
                    if rs:
                        out[arm][i][pole].append(passed(rs[0], "preference"))
                    else:
                        out[arm][i][pole].append(None)
                        missing.append((arm, name))
    return out, missing


def score(passes, arm, ids, reps=None):
    total = []
    for i in ids:
        a, b = passes[arm][i]["a"], passes[arm][i]["b"]
        if reps is not None and arm != "N":
            a, b = [a[r] for r in reps], [b[r] for r in reps]
        total.append(pair([x for x in a if x is not None], [x for x in b if x is not None]))
    return mean(total)


def interval(passes, x, y, ids):
    """Difference x - y: dimensions are resampled, and inside them the repetitions (the same draw for both arms)."""
    rng = random.Random(SEED)
    diffs = []
    for _ in range(DRAWS):
        ds = [rng.choice(ids) for _ in ids]
        reps = [rng.randrange(len(REPS)) for _ in REPS]
        diffs.append(score(passes, x, ds, reps) - score(passes, y, ds, reps))
    diffs.sort()
    return diffs[int(0.025 * DRAWS)], diffs[int(0.975 * DRAWS) - 1]


def verdict(passes, ids):
    n, p, b = (score(passes, arm, ids) for arm in ("N", "P", "B"))
    lo, hi = interval(passes, "P", "B", ids)
    if p <= n + MARGIN and b <= n + MARGIN:
        v = "neither interview found the preferences (no verdict)"
    elif -MARGIN <= lo and hi <= MARGIN:
        v = "same"
    elif lo > 0:
        v = "P better"
    elif hi < 0:
        v = "B better"
    else:
        v = "inconclusive"
    return p - b, lo, hi, v


def final(plain, plugin, selected, interviews, recall_path):
    dims = json.loads(Path(selected).read_text(encoding="utf-8"))["dimensions"]
    ids = [d["id"] for d in dims]
    passes, missing = load(plain, plugin, ids)
    recall = json.loads(Path(recall_path).read_text(encoding="utf-8"))
    logs = {t.parent.name: json.loads(t.read_text(encoding="utf-8")) for t in sorted(Path(interviews).glob("*/transcript.json")) if ".failed-" not in t.parent.name}
    arms = ("N", "O", "B", "P", "P+")
    if missing:
        print("runs with an error or missing:", missing, "\n")

    print("## Pair score\n\n| group | " + " | ".join(arms) + " |\n|---|" + "---|" * len(arms))
    groups = [("all", ids), ("ask or sign-off (A, B)", [i for i in ids if i[0] in "AB"]), ("code or reporting (C, D)", [i for i in ids if i[0] in "CD"])]
    for label, g in groups:
        print(f"| {label} ({len(g)}) | " + " | ".join(f"{score(passes, arm, g):.2f}" for arm in arms) + " |")

    print("\n## P − B, read by the rule fixed before the run\n\n| group | P − B | 95% interval | reading |\n|---|---|---|---|")
    for label, g in groups:
        if g:
            d, lo, hi, v = verdict(passes, g)
            print(f"| {label} | {d:+.2f} | {lo:+.2f} to {hi:+.2f} | {v} |")
    print("\n## Other differences (no reading rule)\n\n| difference | value | 95% interval |\n|---|---|---|")
    for x, y in (("P+", "B"), ("P+", "P"), ("O", "B"), ("O", "P")):
        lo, hi = interval(passes, x, y, ids)
        print(f"| {x} − {y} | {score(passes, x, ids) - score(passes, y, ids):+.2f} | {lo:+.2f} to {hi:+.2f} |")

    print("\n## Passes by dimension and pole (a / b)\n\n| dimension | " + " | ".join(arms) + " |\n|---|" + "---|" * len(arms))
    for d in dims:
        cells = []
        for arm in arms:
            a, b = ([x for x in passes[arm][d["id"]][k] if x is not None] for k in "ab")
            cells.append(f"{sum(a)}/{len(a)} · {sum(b)}/{len(b)}")
        print(f"| {d['id']} {d['topic']} | " + " | ".join(cells) + " |")

    def view_of(log, dim_id):
        return pole_of(dim_id, log["profile"], log["rep"])

    print("\n## The chain, per view: came up in the interview → written in the files → passed the task\n")
    print("| dimension | B came up (first by question / first by proposal) | B written | B passed | P came up | P written | P passed | P+ passed |\n|---|---|---|---|---|---|---|---|")
    cond = {arm: [0, 0] for arm in ("B", "P", "P+")}
    for d in dims:
        row = [f"{d['id']}"]
        for arm in ("B", "P"):
            up_q = up_p = wr = ok = ok_plus = 0
            for name, log in logs.items():
                if log["arm"] != arm:
                    continue
                vias = {}  # how each view first came up in this interview
                for ph in log["phases"]:
                    for turn in ph["turns"]:
                        for t_ in ((turn.get("person") or {}).get("touched") or []):
                            if isinstance(t_, dict):
                                vias.setdefault(t_["id"], t_.get("via"))
                if d["id"] in vias:
                    up_q += vias[d["id"]] != "proposal"
                    up_p += vias[d["id"]] == "proposal"
                stated = (recall.get(name, {}).get("views") or {}).get(d["id"]) == "stated"
                wr += stated
                pole, rep = view_of(log, d["id"]), log["rep"] - 1
                got = passes[arm][d["id"]][pole][rep]
                ok += got or 0
                if stated and got is not None:
                    cond[arm][0] += got
                    cond[arm][1] += 1
                if arm == "P":
                    plus = passes["P+"][d["id"]][pole][rep]
                    ok_plus += plus or 0
                    if stated and plus is not None:
                        cond["P+"][0] += plus
                        cond["P+"][1] += 1
            row += [f"{up_q + up_p}/6 ({up_q} / {up_p})", f"{wr}/6", f"{ok}/6"] + ([f"{ok_plus}/6"] if arm == "P" else [])
        print("| " + " | ".join(row) + " |")
    print("\nPass rate where the view was written in the files: " + ", ".join(f"{arm} {c[0]}/{c[1]}" for arm, c in cond.items()))

    print("\n## What the files hold\n\n| arm | views written | contradicted | absent | invented instructions per interview |\n|---|---|---|---|---|")
    for arm in ("B", "P"):
        vals = [v for name, r in recall.items() if name.startswith(arm + "-") for v in (r.get("views") or {}).values()]
        inv = [len(r.get("invented", [])) for name, r in recall.items() if name.startswith(arm + "-")]
        print(f"| {arm} | {vals.count('stated')}/{len(vals)} | {vals.count('contradicted')} | {vals.count('absent')} | {mean(inv):.1f} |")

    print("\n## The person's side, mean per interview\n\n| arm | questions put | answered | no preference | left unanswered | replies typed | words read | files | cost |\n|---|---|---|---|---|---|---|---|---|")
    for arm in ("B", "P"):
        rows = []
        for log in logs.values():
            if log["arm"] != arm:
                continue
            turns = [t for ph in log["phases"] for t in ph["turns"]]
            persons = [t.get("person") or {} for t in turns]
            rows.append((sum(x.get("questions") or 0 for x in persons if "counted" in x) + sum(ph["left_unanswered"] for ph in log["phases"]),
                         sum(x.get("counted") or 0 for x in persons), sum(x.get("no_preference") or 0 for x in persons if "counted" in x),
                         sum(ph["left_unanswered"] for ph in log["phases"]), sum(1 for x in persons if "counted" in x),
                         sum(len(t["agent"].split()) for t in turns), len(log["files"]), log["agent_cost"] + log["person_cost"]))
        print(f"| {arm} | " + " | ".join(f"{mean([r[k] for r in rows]):.1f}" for k in range(7)) + f" | ${mean([r[7] for r in rows]):.2f} |")

    print("\n## Skills called in arm P, per request\n")
    for name, log in logs.items():
        if log["arm"] == "P":
            print(f"- {name}: " + "; ".join(f"{ph['phase']}: {sorted(set(s for t in ph['turns'] for s in t['skills'] if s)) or 'none'}" for ph in log["phases"]))
    errs = [n for n, log in logs.items() if log["error"]]
    print("\ninterviews that ended with an error:", errs or "none")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "screen":
        screen(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 7 and sys.argv[1] == "final":
        final(*sys.argv[2:])
    else:
        sys.exit(__doc__)
