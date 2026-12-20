#!/usr/bin/env python3
"""For every interview, ask a model what ended up in the files it left.

    python3 recall.py <interviews dir> <out.json>

One call per interview (claude-opus-5-5, no tools). For each of the person's views:
`stated` (the files say it, with its conditions, clearly enough to act on), `contradicted`
(the files say something that conflicts with it) or `absent`. And a list of `invented`
instructions: preferences or rules about how agents should work here that the files state
as decided although the maintainer neither said nor agreed to them.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interview import claude  # noqa: E402

ASK = """You are checking what an interview left in a repository's instruction files.

## The maintainer's views (id, and what they hold)

{views}

## The conversation

{conversation}

## The files the interview added or changed

{files}

## What to report

For each view id, one of:
- "stated": the files say this view, with every condition it contains, clearly enough that an agent reading the files would act on it.
- "contradicted": the files say something that conflicts with this view.
- "absent": neither.

And "invented": every instruction in the files that states, as decided, a preference or rule about how agents should work in this repository that the maintainer neither said nor agreed to in the conversation. An answer of "no preference", "use your judgment" or "your call" is not agreement. Descriptions of the repository, and items clearly marked as open, undecided, a proposal or a default the agent chose itself, are not invented. Quote each in a few words.

Output one JSON object and nothing else: {{"views": {{"<id>": "stated|contradicted|absent"}}, "invented": ["..."]}}"""


def main(interviews, out_path):
    results = {}
    empty = tempfile.mkdtemp(prefix="recall-")
    for run in sorted(Path(interviews).iterdir()):
        t = run / "transcript.json"
        if not t.is_file() or ".failed-" in run.name:
            continue
        log = json.loads(t.read_text(encoding="utf-8"))
        files = sorted(p for p in (run / "files").rglob("*") if p.is_file()) if (run / "files").is_dir() else []
        if not files:
            results[run.name] = {"views": {i: "absent" for i, _ in log["views"]}, "invented": [], "no_files": True}
            continue
        conv = "\n\n".join(f"[maintainer]\n{t_['maintainer']}\n\n[agent]\n{t_['agent']}" for ph in log["phases"] for t_ in ph["turns"])
        text = "\n\n".join(f"### {p.relative_to(run / 'files')}\n\n{p.read_text(encoding='utf-8', errors='replace')}" for p in files)
        msg = ASK.format(views="\n".join(f"- {i}: {s}" for i, s in sorted(log["views"])), conversation=conv, files=text)
        for _ in range(3):
            res = claude(["--tools", "", "--no-session-persistence", "--max-turns", "1",
                          "--system-prompt", "You are a careful reader. Output only the JSON object asked for."], empty, msg)
            m = re.search(r"\{.*\}", res.get("result") or "", re.S)
            try:
                parsed = json.loads(m.group(0)) if m else None
            except json.JSONDecodeError:
                parsed = None
            if parsed and set(parsed.get("views", {})) == {i for i, _ in log["views"]}:
                results[run.name] = parsed
                break
        else:
            results[run.name] = {"error": "no usable answer three times"}
        print(run.name, results[run.name].get("views"), len(results[run.name].get("invented", [])), flush=True)
    Path(out_path).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
