#!/usr/bin/env python3
"""Check that every plugin manifest in this repo points at files that exist, and that the
per-harness manifests agree with each other. Standard library only. Exits 1 on any problem.

    python3 scripts/check-plugin.py

The builds share one source: skills/ and hooks/hud.sh. The manifests are thin:
  plugin.json                      Agent Plugins 1.0 (any client), with Codex's extension
  .claude-plugin/plugin.json       Claude Code
  .claude-plugin/marketplace.json  Claude Code (older Codex reads it too)
  .agents/plugins/marketplace.json Codex
  hooks/hooks.json                 Claude Code's hooks (older Codex runs these too)
  hooks/codex.json                 Codex's hooks
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9]|[-.](?=[a-z0-9]))*$")
ROOT_KEYS = {"$schema", "name", "version", "description", "author", "homepage",
             "repository", "license", "keywords", "extensions"}
problems = []


def bad(msg):
    problems.append(msg)


def load(rel):
    path = os.path.join(ROOT, rel)
    if not os.path.isfile(path):
        bad(f"{rel}: missing")
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except ValueError as e:
        bad(f"{rel}: not valid JSON ({e})")
        return None


def inside(rel):
    """A path in the repo that exists and does not escape it (symlinks resolved)."""
    full = os.path.realpath(os.path.join(ROOT, rel))
    return full.startswith(os.path.realpath(ROOT) + os.sep) or full == os.path.realpath(ROOT), full


def check_path(where, rel, want_dir=False, executable=False):
    ok, full = inside(rel)
    if not ok:
        bad(f"{where}: {rel} is outside the repo")
    elif want_dir and not os.path.isdir(full):
        bad(f"{where}: directory {rel} is missing")
    elif not want_dir and not os.path.isfile(full):
        bad(f"{where}: file {rel} is missing")
    elif executable and not os.access(full, os.X_OK):
        bad(f"{where}: {rel} is not executable")


# The manifests.
root = load("plugin.json") or {}
claude = load(".claude-plugin/plugin.json") or {}
claude_mp = load(".claude-plugin/marketplace.json") or {}
codex_mp = load(".agents/plugins/marketplace.json") or {}

if root.get("$schema") != SCHEMA:
    bad(f"plugin.json: $schema must be {SCHEMA}")
if not (isinstance(root.get("name"), str) and 0 < len(root["name"]) <= 64 and NAME_RE.match(root["name"])):
    bad("plugin.json: name breaks the Agent Plugins name rule")
for key in set(root) - ROOT_KEYS:
    bad(f"plugin.json: unknown top-level field {key!r} (the schema is closed)")

name, version = root.get("name"), root.get("version")
if claude.get("name") != name or claude.get("version") != version:
    bad(f".claude-plugin/plugin.json: name/version {claude.get('name')}/{claude.get('version')} "
        f"differ from plugin.json's {name}/{version}")

for rel, mp in ((".claude-plugin/marketplace.json", claude_mp), (".agents/plugins/marketplace.json", codex_mp)):
    plugins = mp.get("plugins") or []
    if not plugins:
        bad(f"{rel}: lists no plugins")
    for p in plugins:
        if p.get("name") != name:
            bad(f"{rel}: plugin {p.get('name')!r} is not {name!r}")
        src = p.get("source")
        local = src if isinstance(src, str) else (src or {}).get("path") if (src or {}).get("source") == "local" else None
        if local is None:
            continue
        if not local.startswith("./"):
            bad(f"{rel}: source path {local!r} must start with ./")
        # Marketplace paths are relative to the marketplace root, which is the repo root.
        check_path(rel, local, want_dir=True)

# Codex's extension: the hooks it names must exist.
openai = (root.get("extensions") or {}).get("com.openai") or {}
codex_hooks = openai.get("hooks", "./hooks/hooks.json")
codex_hook_files = codex_hooks if isinstance(codex_hooks, list) else [codex_hooks] if isinstance(codex_hooks, str) else []
for rel in codex_hook_files:
    if not rel.startswith("./"):
        bad(f"plugin.json: extensions.com.openai.hooks path {rel!r} must start with ./")
    check_path("plugin.json extensions.com.openai.hooks", rel)

# The hook files. Codex rejects any top-level key but "hooks", so keep it to that.
VAR = re.compile(r"\$\{(CLAUDE_PLUGIN_ROOT|PLUGIN_ROOT)\}/([^\"'\s]+)")


def hook_commands(rel, want_var):
    data = load(rel)
    if data is None:
        return {}
    for key in set(data) - {"hooks"}:
        bad(f"{rel}: top-level field {key!r} (Codex refuses the whole file)")
    seen = {}
    for event, groups in (data.get("hooks") or {}).items():
        for g in groups:
            for h in g.get("hooks", []):
                cmd = h.get("command", "")
                refs = VAR.findall(cmd)
                if not refs:
                    bad(f"{rel} {event}: command does not run a file from the plugin: {cmd}")
                for var, path in refs:
                    if var != want_var:
                        bad(f"{rel} {event}: uses ${{{var}}}, this harness sets ${{{want_var}}}")
                    check_path(f"{rel} {event}", path, executable=True)
                seen.setdefault(event, []).append(VAR.sub("<root>/\\2", cmd).split()[1:2])
    return seen


claude_hooks = hook_commands("hooks/hooks.json", "CLAUDE_PLUGIN_ROOT")
for rel in codex_hook_files:
    rel = rel[2:] if rel.startswith("./") else rel
    if rel == "hooks/hooks.json":
        continue
    codex = hook_commands(rel, "PLUGIN_ROOT")
    if claude_hooks and codex and claude_hooks != codex:
        bad(f"{rel}: its events or hook arguments differ from hooks/hooks.json: "
            f"{sorted(codex)} vs {sorted(claude_hooks)}")

# The skills: each skills/<dir>/SKILL.md, its frontmatter name the directory's name.
skills_dir = os.path.join(ROOT, "skills")
found = 0
for d in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
    path = os.path.join(skills_dir, d, "SKILL.md")
    if not os.path.isdir(os.path.join(skills_dir, d)):
        continue
    if not os.path.isfile(path):
        bad(f"skills/{d}: no SKILL.md")
        continue
    found += 1
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    nm = re.search(r"^name:\s*(\S+)\s*$", m.group(1), re.M) if m else None
    if not nm or nm.group(1) != d:
        bad(f"skills/{d}/SKILL.md: frontmatter name must be {d!r}")
    for ref in sorted(set(re.findall(r"`(references/[^`\s]+\.md)`", text))):
        check_path(f"skills/{d}/SKILL.md", os.path.join("skills", d, ref))
if not found:
    bad("skills/: no skill found")

if problems:
    print("Plugin check failed:")
    for p in problems:
        print("  - " + p)
    sys.exit(1)
print(f"Plugin check passed: {name} {version}, {found} skill(s), hooks for Claude Code and Codex.")
