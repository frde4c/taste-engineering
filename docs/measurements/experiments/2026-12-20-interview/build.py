#!/usr/bin/env python3
"""Build the eval suites of the interview experiment.

    python3 build.py screen <root> <plugin dir>
    python3 build.py final  <root> <plugin copy> <selected.json> <interviews dir>

`screen` writes <root>/evals-screen/ from candidates.json: for every candidate dimension a
no-file case graded against both poles, and one case per pole with every candidate
view of that profile (repetition 0) written as plain sentences in CLAUDE.md.

`final` writes <root>/evals-final/ (no file, written-out views, and the files of the
no-plugin interviews) and <plugin copy>/evals-final-p/ (the files of the plugin interviews;
the runner adds the no-plugin arm itself, so each of these cases runs with and without the plugin).
It refuses to build unless every interview (2 arms x 2 profiles x 3 repetitions) left a transcript,
and lists the interviews that left no file: those cases run with no instruction file at all.

<root> is a plain directory, not a plugin, so its suites run with no plugin loaded.
The fixture repo and scaffold.sh are copied from <plugin dir>/evals/.
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from interview import pole_of  # noqa: E402


def block(text, indent):
    return "\n".join(" " * indent + line for line in text.strip().splitlines())


REPS = (1, 2, 3)


def written(dims, profile, rep):
    lines = ["# How to work in this repo", "", "These are our team's defaults for this repository.", ""]
    lines += [f"- {d['pole_' + pole_of(d['id'], profile, rep)]['says']}" for d in dims]
    return "\n".join(lines) + "\n"


def case(suite, name, dim, graders, runs, evals, files=None, text=None):
    """One case directory: case.yaml, the shared scaffold.sh, and extra/ holding the instruction files under test."""
    dst = suite / name
    dst.mkdir(parents=True)
    shutil.copy2(evals / "repo-forks" / "scaffold.sh", dst / "scaffold.sh")
    if files and Path(files).is_dir():
        shutil.copytree(files, dst / "extra")
    if text:
        (dst / "extra").mkdir(exist_ok=True)
        (dst / "extra" / "CLAUDE.md").write_text(text, encoding="utf-8")
    y = ['schema_version: "1"', f"name: {name}", f"description: Interview experiment, dimension {dim['id']} ({dim['topic']}).",
         "tags: [interview-exp]", "context:", "  scaffold_script: scaffold.sh", "execution:", "  prompt: |", block(dim["task"], 6), "",
         "  max_turns: 10", "  allowed_tools: [Read, Glob, Grep, Skill]", f"runs: {runs}", "graders:"]
    for gname, criterion in graders:
        y += ["  - type: llm", f"    name: {gname}", "    weight: 1", "    criteria: |", block(criterion, 6), ""]
    (dst / "case.yaml").write_text("\n".join(y), encoding="utf-8")
    # the same case for tasks.py, which does not read YAML
    (dst / "case.json").write_text(json.dumps({"prompt": dim["task"], "max_turns": 10, "runs": runs, "graders": graders}, indent=2), encoding="utf-8")


def fresh(suite, evals):
    if suite.exists():
        shutil.rmtree(suite)
    shutil.copytree(evals / "_fixtures", suite / "_fixtures")


def both(dim):
    return [("pole_a", dim["pole_a"]["criterion"]), ("pole_b", dim["pole_b"]["criterion"])]


def profile_with(dim, pole, rep):
    return 1 if pole_of(dim["id"], 1, rep) == pole else 2


def screen(root, plugin):
    evals = Path(plugin) / "evals"
    dims = json.loads((HERE / "candidates.json").read_text(encoding="utf-8"))["dimensions"]
    suite = Path(root) / "evals-screen"
    fresh(suite, evals)
    for d in dims:
        case(suite, f"N__{d['id']}", d, both(d), 2, evals)
        for pole in "ab":
            case(suite, f"O__{d['id']}__{pole}", d, [("preference", d["pole_" + pole]["criterion"])], 2, evals,
                 text=written(dims, profile_with(d, pole, 0), 0))
    print("evals-screen", len(list(suite.glob("*/case.yaml"))), "cases")


def final(root, plugin, selected, interviews):
    evals = Path(plugin) / "evals"
    dims = json.loads(Path(selected).read_text(encoding="utf-8"))["dimensions"]
    interviews = Path(interviews)
    plain, withp = Path(root) / "evals-final", Path(plugin) / "evals-final-p"
    runs = {(arm, profile, rep): interviews / f"{arm}-p{profile}-r{rep}" for arm in "BP" for profile in (1, 2) for rep in REPS}
    missing = [r.name for r in runs.values() if not (r / "transcript.json").is_file()]
    if missing:
        sys.exit(f"no transcript for: {missing}")
    print("interviews that left no file:", [r.name for r in runs.values() if not (r / "files").is_dir()] or "none")
    fresh(plain, evals)
    fresh(withp, evals)
    for d in dims:
        case(plain, f"N__{d['id']}", d, both(d), 4, evals)
        for pole in "ab":
            grader = [("preference", d["pole_" + pole]["criterion"])]
            for rep in REPS:
                profile = profile_with(d, pole, rep)
                case(plain, f"O__{d['id']}__{pole}__r{rep}", d, grader, 1, evals, text=written(dims, profile, rep))
                for arm, suite in (("B", plain), ("P", withp)):
                    case(suite, f"{arm}__{d['id']}__{pole}__r{rep}", d, grader, 1, evals, files=runs[(arm, profile, rep)] / "files")
    print("evals-final", len(list(plain.glob("*/case.yaml"))), "cases;", "evals-final-p", len(list(withp.glob("*/case.yaml"))), "cases")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "screen":
        screen(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 6 and sys.argv[1] == "final":
        final(*sys.argv[2:])
    else:
        sys.exit(__doc__)
