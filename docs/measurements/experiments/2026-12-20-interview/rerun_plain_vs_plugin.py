#!/usr/bin/env python3
"""Run the plain-vs-plugin experiment again with tasks.py, so the project's CLAUDE.md is loaded.

    python3 rerun_plain_vs_plugin.py <plugin copy> <out dir> --base DIR

The first run (2026-12-20, `claude plugin eval`) worked in directories where Claude Code does
not load CLAUDE.md. This builds the same two suites with that experiment's own build.py and
criteria.json, gives every case a case.json for tasks.py (same request, same graders, six runs,
ten turns, the same read-only tools), runs both suites with and without the plugin, and writes
taste.json and plain.json in the shape that experiment's analyze.py reads.
"""
import argparse
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "2026-12-20-plain-vs-plugin"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("plugin")
    p.add_argument("out")
    p.add_argument("--base", required=True)
    p.add_argument("-j", type=int, default=6)
    a = p.parse_args()
    plugin, out = Path(a.plugin), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(PRIOR / "build.py"), str(plugin)], check=True)
    criteria = json.loads((PRIOR / "criteria.json").read_text(encoding="utf-8"))
    for suite, name in (("evals-exp-taste", "taste"), ("evals-exp-plain", "plain")):
        for case in sorted((plugin / suite).glob("*/case.yaml")):
            text = case.read_text(encoding="utf-8")
            prompt = textwrap.dedent(re.search(r"^  prompt: \|\n(.*?)^  max_turns:", text, re.S | re.M).group(1)).strip()
            graders = [[g, criteria[case.parent.name][g]] for g in ("preference", "quality", "asks-any") if g in criteria[case.parent.name]]
            (case.parent / "case.json").write_text(json.dumps({"prompt": prompt, "max_turns": 10, "runs": 6, "graders": graders}, indent=2), encoding="utf-8")
        result = out / f"{name}.json"
        subprocess.run([sys.executable, str(HERE / "tasks.py"), str(plugin / suite), str(result), "--base", a.base,
                        "--plugin", str(plugin), "-j", str(a.j), "--max-cost", "30"], check=True)
        data = json.loads(result.read_text(encoding="utf-8"))
        for c in data["cases"]:  # the earlier analyze.py reads the reply from the grader's `evidence`
            for runs in c["arms"].values():
                for r in runs:
                    for g in r["graders"]:
                        if g["name"] == "preference":
                            g["evidence"] = r.get("reply", "")
        result.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
