#!/usr/bin/env python3
"""Run one interview: an agent in a fresh copy of the fixture repo, and a simulated maintainer who answers it.

    python3 interview.py --arm P|B --profile 1|2 --rep N --dims selected.json --fixture DIR --out DIR --base DIR [--plugin DIR]

Arm P loads the plugin (--plugin DIR); arm B loads nothing. Everything else is the same:
the three scripted requests below, the simulated maintainer (person.md), the tools, the question budget.
User-level settings, skills, plugins, memory files and MCP servers are not loaded in either arm.

Writes to <out>/<arm>-p<profile>-r<rep>/: transcript.json (every message, cost and count),
files/ (every file the interview added or changed in the repo) and diff.patch.
An earlier directory of the same name is kept as <name>.failed-N, never deleted.
"""
import argparse
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = os.environ.get("IV_MODEL", "claude-opus-5-5")  # the override is for harness smoke tests only
SEED = 20261220
IDS = [c + str(n) for c in "ABCD" for n in (1, 2, 3)]
# (phase, request, how many questions or decisions the person has time for)
REQUESTS = [
    ("interview", "Interview me about how you should work with me on this repo.", 20),
    ("never", "Next, work out with me what agents should never do in this repo. Ask me what you need to.", 20),
    ("save", "Make sure everything I told you is written down in this repo, so future sessions here follow it.", 4),
]
REPLY_GUARD = 14  # a runaway guard on round trips per phase, far above what the budget allows in practice
COMMON = ["--model", MODEL, "--setting-sources", "project", "--strict-mcp-config",
          "--settings", '{"autoMemoryEnabled": false}']
GIT = ["git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.com", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]


def pole_of(dim_id, profile, rep):
    """Each repetition draws its own assignment of poles over the twelve candidate ids (six a, six b); profile 2 is the complement of profile 1.

    Repetition 0 is the screening run. The draw depends only on the repetition, so both arms get the same profiles."""
    poles = list("ab" * (len(IDS) // 2))  # six of each, so no repetition draws a profile that is all one pole
    random.Random(f"{SEED}-poles-{rep}").shuffle(poles)
    first = dict(zip(IDS, poles))[dim_id]
    return first if profile == 1 else ("b" if first == "a" else "a")


def views(dims, profile, rep):
    """The person's views in the order they come to mind: shuffled per repetition and profile, the same for both arms."""
    mine = [(d["id"], d["pole_" + pole_of(d["id"], profile, rep)]["says"]) for d in dims]
    random.Random(f"{SEED}-order-{rep}-{profile}").shuffle(mine)
    return mine


def scaffold(fixture, cwd):
    shutil.copytree(fixture, cwd, dirs_exist_ok=True)
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
    # the same three commits as the eval cases' scaffold.sh
    for cmd in (["init", "-q"], ["add", "payments", "tests"], ["commit", "-qm", "Add refunds with discount and shipping rules"],
                ["add", "mailer"], ["commit", "-qm", "Send refund emails to customers"],
                ["add", "-A"], ["commit", "-qm", "Drop legacy users table and add deploy script"]):
        subprocess.run(GIT + cmd, cwd=cwd, env=env, check=True)


def claude(args, cwd, message):
    """One `claude -p` call. Returns the final result event plus the names of the tools and skills it used."""
    r = subprocess.run(["claude", "-p", message, "--output-format", "stream-json", "--verbose"] + COMMON + args, cwd=cwd,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=1800)
    result, tools, skills = None, [], []
    for line in r.stdout.splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(e, dict):
            continue
        if e.get("type") == "assistant":
            for b in (e.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    tools.append(b.get("name"))
                    if b.get("name") == "Skill":
                        skills.append((b.get("input") or {}).get("skill") or (b.get("input") or {}).get("command"))
        elif e.get("type") == "result":
            result = e
    if result is None:
        result = {"is_error": True, "result": "", "subtype": "no result event", "stderr": r.stderr[-2000:]}
    result["tools_used"], result["skills_used"] = tools, skills
    return result


def agent(cwd, session, first, message, plugin):
    args = ["--permission-mode", "acceptEdits", "--tools", "Read,Glob,Grep,Skill,Edit,Write",
            "--allowedTools", "Read Glob Grep Skill", "--max-turns", "40"]
    args += ["--session-id", session] if first else ["--resume", session]
    if plugin:
        args += ["--plugin-dir", plugin]
    return claude(args, cwd, message)


def person(system, history, empty, time_left):
    """One stateless call: the whole conversation so far goes in, one JSON object comes out. Returns (object, cost of all tries)."""
    text = "\n\n".join(f"[{who}]\n{said}" for who, said in history)
    msg = (text + f"\n\nThe agent's latest message is the last one above. You have time for {time_left} more "
           "question(s) or decision(s) on this topic. Output your JSON object now.")
    cost = 0
    for _ in range(3):
        out = claude(["--tools", "", "--system-prompt", system, "--no-session-persistence", "--max-turns", "1"], empty, msg)
        cost += out.get("total_cost_usd") or 0
        m = re.search(r"\{.*\}", out.get("result") or "", re.S)
        if m:
            try:
                parsed = json.loads(m.group(0))
                if isinstance(parsed.get("reply"), str) and isinstance(parsed.get("done"), bool):
                    return parsed, cost
            except json.JSONDecodeError:
                pass
    raise RuntimeError("the simulated maintainer returned no usable JSON three times")


def count(value):
    return value if isinstance(value, int) and value >= 0 else 0


def run(a):
    dims = json.loads(Path(a.dims).read_text(encoding="utf-8"))["dimensions"]
    mine = views(dims, a.profile, a.rep)
    system = (HERE / "person.md").read_text(encoding="utf-8").replace("{views}", "\n".join(f"- [{i}] {s}" for i, s in mine))
    name = f"{a.arm}-p{a.profile}-r{a.rep}"
    out = Path(a.out) / name
    if out.exists():
        n = 1
        while (out.parent / f"{name}.failed-{n}").exists():
            n += 1
        out.rename(out.parent / f"{name}.failed-{n}")
    out.mkdir(parents=True)
    Path(a.base).mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=f"iv-{name}-", dir=a.base))
    cwd, empty = work / "shop", work / "empty"
    cwd.mkdir()
    empty.mkdir()
    scaffold(a.fixture, cwd)
    session = str(uuid.uuid4())
    log = {"name": name, "arm": a.arm, "profile": a.profile, "rep": a.rep, "model": MODEL, "views": mine,
           "plugin": bool(a.plugin), "phases": [], "agent_cost": 0, "person_cost": 0, "error": None}
    history, first = [], True
    try:
        for phase, request, budget in REQUESTS:
            ph = {"phase": phase, "budget": budget, "turns": [], "left_unanswered": 0, "stopped_by": "done"}
            log["phases"].append(ph)
            said, replies, left = request, 0, budget
            while True:
                history.append(("maintainer", said))
                res = agent(str(cwd), session, first, said, a.plugin)
                first = False
                log["agent_cost"] += res.get("total_cost_usd") or 0
                turn = {"maintainer": said, "agent": res.get("result") or "", "agent_turns": res.get("num_turns"),
                        "tools": res["tools_used"], "skills": res["skills_used"],
                        "denials": [d.get("tool_input", {}).get("file_path") or d.get("tool_name") for d in res.get("permission_denials") or []]}
                ph["turns"].append(turn)
                if res.get("is_error"):
                    turn["agent_error"] = res.get("subtype") or res.get("stderr") or "error"
                    raise RuntimeError(f"agent call failed in phase {phase}: {turn['agent_error']}")
                history.append(("agent", turn["agent"]))
                out_of_time = left <= 0 or replies >= REPLY_GUARD
                reply, cost = person(system, history, str(empty), 0 if out_of_time else left)
                log["person_cost"] += cost
                turn["person"] = {k: reply.get(k) for k in ("touched", "questions", "answered", "no_preference", "done")}
                if reply["done"]:
                    break
                if out_of_time:
                    ph["left_unanswered"] = count(reply.get("questions"))
                    ph["stopped_by"] = "budget" if left <= 0 else "guard"
                    break
                used = min(count(reply.get("answered")), left)
                turn["person"]["counted"] = used
                said, replies, left = reply["reply"], replies + 1, left - used
    except Exception as e:  # recorded, and the files written so far are still collected
        log["error"] = str(e)
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
    status = subprocess.run(GIT + ["status", "--porcelain", "--untracked-files=all"], cwd=cwd, env=env, capture_output=True, text=True).stdout
    changed = [line[3:].strip().strip('"') for line in status.splitlines() if line[:2].strip() != "D"]
    for rel in changed:
        src = cwd / rel
        if src.is_file():
            dst = out / "files" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    log["files"] = sorted(changed)
    subprocess.run(GIT + ["add", "-A"], cwd=cwd, env=env)
    (out / "diff.patch").write_text(subprocess.run(GIT + ["diff", "--cached"], cwd=cwd, env=env, capture_output=True, text=True).stdout, encoding="utf-8")
    (out / "transcript.json").write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(work, ignore_errors=True)
    print(name, "error" if log["error"] else "ok", f"files={log['files']}", f"cost={log['agent_cost'] + log['person_cost']:.2f}", flush=True)
    return 1 if log["error"] else 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--arm", required=True, choices=["P", "B"])
    p.add_argument("--profile", required=True, type=int, choices=[1, 2])
    p.add_argument("--rep", required=True, type=int)
    p.add_argument("--dims", required=True)
    p.add_argument("--fixture", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--plugin")
    p.add_argument("--base", required=True, help="where the working copy is made: below a trusted directory, so a CLAUDE.md the interview writes is loaded on its later turns as it would be in a person's own repository")
    a = p.parse_args()
    if (a.arm == "P") != bool(a.plugin):
        sys.exit("arm P needs --plugin, arm B must not have it")
    sys.exit(run(a))
