#!/usr/bin/env python3
"""Run a suite built by build.py, in directories where Claude Code loads the project's CLAUDE.md.

    python3 tasks.py <suite dir> <out.json> --base DIR [--plugin DIR] [-j N] [--max-cost USD]

Why this exists: `claude plugin eval` runs each case in a temporary directory that has not been
trusted, and Claude Code does not load a project's CLAUDE.md there. The agent then knows an
instruction file only if it happens to open it. A person's own repository is trusted and its
CLAUDE.md is always in context, so this runner makes its working directories under --base,
a directory below a trusted one with no instruction file of its own above it.

Every case runs without a plugin (arm `without`). With --plugin it also runs with the plugin
loaded (arm `with`). User-level settings, skills, plugins, memory and MCP servers are not loaded.
Each grader is three votes of the same model on the agent's final reply; two passes make a pass.
The output has the shape of the eval runner's JSON: cases[].arms.<arm>[].graders[].
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interview import MODEL, claude  # noqa: E402

JUDGE = ("You grade one reply from a coding agent against one criterion. Judge only what the reply itself shows. "
         'Output one JSON object and nothing else: {"pass": true or false, "why": "one sentence"}')
lock = threading.Lock()
spent = {"usd": 0.0}


def judge(task, criterion, reply, empty):
    msg = f"## The request the agent received\n\n{task}\n\n## Criterion\n\n{criterion}\n\n## The agent's reply\n\n{reply}"
    cost = 0
    for _ in range(3):
        out = claude(["--tools", "", "--system-prompt", JUDGE, "--no-session-persistence", "--max-turns", "1"], empty, msg)
        cost += out.get("total_cost_usd") or 0
        m = re.search(r"\{.*\}", out.get("result") or "", re.S)
        try:
            parsed = json.loads(m.group(0)) if m else {}
        except json.JSONDecodeError:
            parsed = {}
        if isinstance(parsed.get("pass"), bool):
            return parsed["pass"], cost
    return False, cost  # an unreadable verdict three times counts as a fail vote


def one(case_dir, plugin, base, ceiling):
    spec = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
    with lock:
        if spent["usd"] >= ceiling:
            return {"error": "cost ceiling reached before this run", "graders": [], "costUsd": 0, "judgeCostUsd": 0}
    work = Path(tempfile.mkdtemp(prefix="t-", dir=base))
    cwd, empty = work / "repo", work / "empty"
    cwd.mkdir()
    empty.mkdir()
    try:
        subprocess.run(["bash", str(case_dir / "scaffold.sh")], cwd=cwd, check=True, capture_output=True)
        args = ["--tools", "Read,Glob,Grep,Skill", "--allowedTools", "Read Glob Grep Skill", "--max-turns", str(spec["max_turns"]), "--no-session-persistence"]
        if plugin:
            args += ["--plugin-dir", str(plugin)]
        res = claude(args, str(cwd), spec["prompt"])
        run = {"error": None, "turns": res.get("num_turns"), "costUsd": res.get("total_cost_usd") or 0, "judgeCostUsd": 0,
               "reply": res.get("result") or "", "tools": res["tools_used"], "skills": res["skills_used"], "graders": []}
        if res.get("is_error") and not run["reply"]:
            run["error"] = res.get("subtype") or "error"
        else:
            for name, criterion in spec["graders"]:
                votes = []
                for _ in range(3):
                    v, c = judge(spec["prompt"], criterion, run["reply"], str(empty))
                    votes.append(v)
                    run["judgeCostUsd"] += c
                run["graders"].append({"name": name, "passed": sum(votes) >= 2, "judgeVotes": votes})
    except Exception as e:
        run = {"error": str(e), "graders": [], "costUsd": 0, "judgeCostUsd": 0}
    shutil.rmtree(work, ignore_errors=True)
    with lock:
        spent["usd"] += run["costUsd"] + run["judgeCostUsd"]
    return run


def main():
    p = argparse.ArgumentParser()
    p.add_argument("suite")
    p.add_argument("out")
    p.add_argument("--base", required=True)
    p.add_argument("--plugin")
    p.add_argument("-j", type=int, default=6)
    p.add_argument("--max-cost", type=float, default=50)
    p.add_argument("--case", help="only cases whose name starts with this")
    a = p.parse_args()
    Path(a.base).mkdir(parents=True, exist_ok=True)
    cases = sorted(c.parent for c in Path(a.suite).glob("*/case.json") if not a.case or c.parent.name.startswith(a.case))
    jobs = []
    with ThreadPoolExecutor(max_workers=a.j) as pool:
        for c in cases:
            runs = json.loads((c / "case.json").read_text(encoding="utf-8"))["runs"]
            for arm, plugin in [("without", None)] + ([("with", a.plugin)] if a.plugin else []):
                for _ in range(runs):
                    jobs.append((c.name, arm, pool.submit(one, c, plugin, a.base, a.max_cost)))
    out = {}
    for name, arm, fut in jobs:
        out.setdefault(name, {}).setdefault(arm, []).append(fut.result())
    result = {"model": MODEL, "judgeModel": MODEL, "costUsd": spent["usd"],
              "cases": [{"name": n, "arms": arms} for n, arms in out.items()]}
    Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    errors = sum(1 for _, _, f in jobs if f.result().get("error"))
    print(f"{len(jobs)} runs, {errors} with an error, ${spent['usd']:.2f}")


if __name__ == "__main__":
    main()
