#!/usr/bin/env python3
"""Check that every manifest names the same plugin version and that local plugin paths exist.

Codex has no `plugin validate` command, so its marketplace is checked here:
the Claude and Codex plugin manifests, the Claude marketplace (metadata and
plugin entry) and the Codex marketplace must all carry one version, and every
local source path must point at a folder with a plugin manifest in it.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def versions():
    found, problems = {}, []
    found[".claude-plugin/marketplace.json metadata"] = load(".claude-plugin/marketplace.json").get("metadata", {}).get("version")
    for p in load(".claude-plugin/marketplace.json").get("plugins", []):
        found[f".claude-plugin/marketplace.json {p['name']}"] = p.get("version")
        problems += check_path(p.get("source"), ".claude-plugin")
    codex = load(".agents/plugins/marketplace.json")
    found[".agents/plugins/marketplace.json"] = codex.get("version")
    for p in codex.get("plugins", []):
        src = p.get("source", {})
        if src.get("source") == "local":
            problems += check_path(src.get("path"), ".codex-plugin")
    for agent in (".claude-plugin", ".codex-plugin"):
        found[f"plugins/taste-engineering/{agent}/plugin.json"] = load(f"plugins/taste-engineering/{agent}/plugin.json").get("version")
    if len(set(found.values())) != 1:
        problems.append("versions differ: " + ", ".join(f"{k}={v}" for k, v in found.items()))
    return found, problems


def check_path(path, manifest_dir):
    if not isinstance(path, str):
        return []
    target = ROOT / path
    if not (target / manifest_dir / "plugin.json").is_file():
        return [f"source path {path} has no {manifest_dir}/plugin.json"]
    return []


def main():
    found, problems = versions()
    for p in problems:
        print(p)
    print(f"{len(found)} version field(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
