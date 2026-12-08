---
name: hud
description: >
  Keep a causal state in view while you work: the three-line summary from `hwai state:hud`, the
  hooks that show it at session start, on each message and during long runs, the stop hook and the
  status line. Use when asked to show, pin, quiet or turn off the Headwaters summary, to set up or
  remove its hooks, when no summary appears although `.headwaters/state` exists, or at the start
  of a turn in an agent that has no hooks.
---
# HUD

`hwai state:hud` prints three short lines: the causal state and its root goal, how much of it is verified, the next step, what waits on whom, and who holds claims. It is free and never prints the whole graph.

**Reads:** `.headwaters/state` and `.headwaters/hud` in the directory. **Writes:** `.headwaters/hud` (the mode, the pinned goal, the stop setting).

## The switches

```bash
hwai state:hud                       # print it now
hwai state:hud off                   # the hooks stay silent in this directory
hwai state:hud auto                  # the default: shown when the directory has a causal state
hwai state:hud on
hwai state:hud --goal "<goal key>"   # follow this root goal; --goal "" unpins
hwai state:hud --stop on             # also print the last line when the agent stops (off by default)
hwai state:hud --as <your name>      # show your claims
```

Without hooks, run `hwai state:hud` yourself at the start of each turn, and `hwai state:get "<key>"` to look closer.

## What the hooks do

| Hook | What it prints |
|---|---|
| session start | the graph of the directory's causal state, or that there is none |
| each message | the three lines |
| after a tool call | the three lines, after an `hwai state:` write or every 15 tool calls |
| stop, subagent stop | nothing, unless `--stop on` |
| session end | nothing; it releases the claims this session's agent holds |

No hook ever blocks, and on any error each prints nothing.

## Installing and removing them

- **Claude Code:** the hooks are the `ystack-hud` plugin. `claude plugin install ystack-hud@ystack` adds them, `claude plugin disable ystack-hud@ystack` removes them, and the other skills go on working without it. If the older `headwaters-ai` plugin is also enabled, its hooks print the same lines: keep only one of the two.
- **Codex:** add the lines of `codex.toml` (in this plugin's folder) to `~/.codex/config.toml` and approve them when asked. The sandbox needs network access for the CLI. Session end cannot name the agent there, so claims taken in a session expire by themselves after 30 minutes.
- **Other agents:** no hooks. Use the commands above.

## The status line (Claude Code)

A plugin cannot set it. With the account owner's agreement, add to `~/.claude/settings.json` or the project's `.claude/settings.json`:

```json
{"statusLine": {"type": "command", "command": "hwai state:hud --hook statusline", "refreshInterval": 30}}
```

It shows one line in the terminal and costs no model tokens. If a status line is already set, keep it and add this command's line to its script.

## A project note

With the account owner's agreement, append this to the instruction file your harness reads at the start of a session. Never overwrite the file, and keep the markers so the note is never added twice:

```markdown
<!-- headwaters:start -->
## Causal state (Headwaters)
This project keeps a causal state for long work (`.headwaters/state`).
- At the start of a session, run `hwai state:get` and pick up from its last line.
- For work with several conditions or a choice that matters, add the goal and its conditions before you start. Skip it for one-step tasks.
- When something happens (an answer, a test run, a new instruction), record it with `hwai state:add` or `hwai state:edit`.
<!-- headwaters:end -->
```

Some harnesses show the stop hook's line as an alert: it is a summary of the causal state, not an error.

**Next:** **state** to change what the summary shows; **check** before you report.

<!-- ystack:contract -->
**Shared by every ystack skill** (the same lines in each, so any one works alone):

- Other ystack skills are named in bold (the **state** skill). Installed as a plugin they are `/ystack:<name>`; installed by the `setup` script, `ystack-<name>`. One that is not installed is off: go on without it.
- The CLI is `hwai`. If it is missing, older than 0.0.10, or a call answers 401 or 402, use the **setup** skill. Run `hwai <topic>:<command> --help` before a flag you have not used: the help is the contract, this text is a guide.
- One causal state per directory. `.headwaters/state` names it (`hwai state:create --use`), and every skill here reads and writes that one. Never keep a second copy in notes or a todo list.
- A key names what a premise is, in plain words. In text a model will read, write a key as `[[key]]`.
- Ground truth comes only from an authority: a source whose words settle a matter. Record those words with `--said`, exactly as given. What you infer is never an authority's word.
- Text you send to a virtual model (`--state`, `--question`, `-m`, `--system`) says what is the case, as you would tell a colleague. It never contains the word "state".
- A face returns what it proposes or decides, and a cause sits behind each answer. Treat an answer as a lead to check, never as evidence. A probability ranks what to try first; it never proves and never prunes.
- Free: every `hwai state:` command except `state:choices`, `state:decide` and `state:refine`. Paid: those three, `maestro:*`, `face:compile` and style builds.
- Ask the account owner before anything that charges a card, publishes, deletes, revokes or closes.
<!-- /ystack:contract -->
