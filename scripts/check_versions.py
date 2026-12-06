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


PLUGIN = "taste-engineering"


def versions():
    found, problems = {}, []
    claude = load(".claude-plugin/marketplace.json")
    found[".claude-plugin/marketplace.json metadata"] = claude.get("metadata", {}).get("version")
    entry = entry_named(claude, ".claude-plugin/marketplace.json", problems)
    if entry is not None:
        found[f".claude-plugin/marketplace.json {PLUGIN}"] = entry.get("version")
        problems += check_path(entry.get("source"), ".claude-plugin", ".claude-plugin/marketplace.json")
    codex = load(".agents/plugins/marketplace.json")
    found[".agents/plugins/marketplace.json"] = codex.get("version")
    entry = entry_named(codex, ".agents/plugins/marketplace.json", problems)
    if entry is not None:
        src = entry.get("source") or {}
        if src.get("source") != "local":
            problems.append(f".agents/plugins/marketplace.json: {PLUGIN} source is not local")
        else:
            problems += check_path(src.get("path"), ".codex-plugin", ".agents/plugins/marketplace.json")
    for agent in (".claude-plugin", ".codex-plugin"):
        found[f"plugins/{PLUGIN}/{agent}/plugin.json"] = load(f"plugins/{PLUGIN}/{agent}/plugin.json").get("version")
    if len(set(found.values())) != 1 or None in found.values():
        problems.append("versions differ: " + ", ".join(f"{k}={v}" for k, v in found.items()))
    return found, problems


def entry_named(marketplace, where, problems):
    entries = [p for p in marketplace.get("plugins", []) if p.get("name") == PLUGIN]
    if len(entries) != 1:
        problems.append(f"{where}: expected one {PLUGIN} entry, found {len(entries)}")
        return None
    return entries[0]


def check_path(path, manifest_dir, where):
    if not isinstance(path, str) or not path:
        return [f"{where}: {PLUGIN} source path missing"]
    if not (ROOT / path / manifest_dir / "plugin.json").is_file():
        return [f"{where}: source path {path} has no {manifest_dir}/plugin.json"]
    return []


def main():
    found, problems = versions()
    for p in problems:
        print(p)
    print(f"{len(found)} version field(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
