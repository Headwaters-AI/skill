# ystack

ystack is the why layer for AI: small skills that let a coding agent keep what must be true, ask a point of view at a fork, rank, test, and check before it says done, on Headwaters causal states, faces and Maestro. Each skill does one job, works alone, and can be turned off.

| Skill | When it comes up | Reads | Writes | Pack |
|---|---|---|---|---|
| `ystack` | Headwaters or ystack is mentioned and no other skill has been picked | nothing | nothing | lean |
| `setup` | no CLI, 401, 402, keys, plans, cost, installing and switching skills | `hwai --version`, the account | `~/.headwaters/config.json` through the CLI | lean |
| `state` | two or more conditions, a choice that matters, something only an authority can settle | `.headwaters/state`, `state:get` | premises and test results | lean |
| `choices` | a fork with no listed options | what you send, or a premise | candidates under a premise | lean |
| `decide` | known options to rank, a yes or no, a grade | what you send, or a premise | a ranking on the candidates | lean |
| `challenge` | "Challenge due", or a choice between readings to settle | `state:get`, the given input | a head-to-head test and its result | lean |
| `check` | about to say "done" | `state:get`, `state:items` | results you already hold | lean |
| `hud` | keep the summary in view; hooks; status line | `.headwaters/state`, `.headwaters/hud` | `.headwaters/hud` | lean |
| `refine` | a goal whose conditions are unknown: split it yourself, ask a face what it leaves out | the goal and what it reads | premises you write; a chat turn per question | full |
| `cascade` | options, then a ranking, then words; model strings and decoders | what you send | nothing | full |
| `chat` | talk with a face | your messages | a local thread file | full |
| `voice` | write in a person's own voice; styles | the face's own writing | uploads and style builds | full |
| `faces` | find, make, compile, share a face | the face catalog | faces and sources | full |
| `groups` | a named set of faces, a panel, a composite | groups and members | groups | full |
| `why` | "why did we", catching up, handoff | `state:get`, `state:items` | nothing | full |
| `dispatch` | many small pieces for cheaper models | the model list, the leaves | notes, a lessons file | full |
| `api` | code that calls the HTTP API | the live docs | your code | full |

References that load only when needed: `state/references/AFTER-DEPLOY.md`, `state/references/rapid-prototyping.md`, `faces/references/me-dev.md`, `cascade/references/nlsp.md`.

## How they share

- **One causal state per directory.** `.headwaters/state` names it, every skill reads and writes that one, and the server keeps its history. No skill keeps notes of its own.
- **One contract.** `shared/CONTRACT.md` is written into every `SKILL.md` between `ystack:contract` markers by `scripts/build`, so a skill installed alone still carries the rules. `scripts/build --check` fails when one has drifted.
- **Handoffs by name.** Each skill ends with a "Next" line naming the skill that follows. A skill that is turned off is simply skipped.

## Names

Claude Code namespaces a plugin's skills by the plugin, so inside the `ystack` plugin the folders keep short names and appear as `/ystack:state`, `/ystack:check` and so on. A plain skills folder (`~/.claude/skills`, `~/.codex/skills`, `~/.agents/skills`) has no namespace, so `setup` installs them as `ystack-state`, `ystack-check`, ..., and the router as `ystack`. `--no-prefix` installs the short names where nothing else would collide.

## Layout

```
.claude-plugin/marketplace.json   the ystack marketplace: plugins ystack (the skills) and ystack-hud (the hud skill and hooks)
.claude-plugin/plugin.json        the ystack plugin (Claude Code, Codex)
plugin.json                       the same plugin in the open Agent Plugins 1.0 format
skills/<name>/SKILL.md            fifteen skills, some with references/
plugins/hud/                      the hud skill, hooks/hooks.json (Claude Code), codex.toml (Codex)
packs.json                        lean and full
setup                             copies chosen skills into any agent's skills folder
shared/CONTRACT.md, scripts/build the shared lines and the script that writes them in
scripts/check-flags               checks every command and flag the skills teach against hwai --help
TESTING.md                        install, switch, test; coverage against the old skill; side by side
```

## Install

- **Claude Code:** `claude plugin marketplace add <this folder>`, then `claude plugin install ystack@ystack` (every skill) and, for the hooks, `claude plugin install ystack-hud@ystack`.
- **Codex and other agents:** `./setup --host codex` or `./setup --dir <a skills folder>`. The default is the lean pack; `--pack full` is the full replacement for the old `headwaters-ai` skill. `./setup --help` lists the switches.

The CLI: `npm install -g @headwaters-ai/cli` (the command is `hwai`). ystack is written against `hwai` 0.0.10, and `scripts/check-flags` proves it. Sections headed "After the next deploy" describe what is not live in that release and say how to tell when it is.

See `TESTING.md`, which also maps every section of the old skill to the ystack skill that now carries it.
