# Setup

## The CLI

```
npm install -g @headwaters-ai/cli     # needs Node 20 or later; the command is hwai
hwai --version
```

The state commands and the hooks need `hwai` 0.0.8 or later, and the flags the skill now uses (`--kind`, `--needs`, `--reads`, `--context`, `--complete`, `--causal-state`, and the parts on `state:get`) need 0.1.0 or later. If `hwai --version` shows an older one, run `npm install -g @headwaters-ai/cli@latest`.

## A key

```
hwai account:register --email you@example.com --username yourname   # a new account
hwai account:login                                                   # or a sign-in page in your browser (log in or create an account)
hwai account:login yourname                                          # or type the password here
hwai account:login --device                                          # or approve a code on the website (Connect and Pro)
hwai key:create          # a key for programs

hwai local               # Headwaters Local: the Headwaters app on this computer, signed in through hwai (0.3.47+)
hwai local --kill        # close it
```

For a new user, `QUICKSTART.md` walks through signing up, the plans and payment step by step.

`account:login` with no account (hwai 0.3.46 or later) opens a sign-in page in the user's browser, served by hwai on this computer, where they log in or create an account: you can run it, and it waits up to 10 minutes. The password goes from their browser to hwai, never through you. `account:register` and `account:login <name>` the user runs themselves: each asks for the password without showing it. Never put a password on a command line. `account:login --device` asks for no password, so you can run it (add `--no-browser`) and show the user the link and code it prints. It waits up to 10 minutes. This sign-in spends only the plan's allowance, never credits, and cannot reach billing, API keys or closing the account.

Or set `HEADWATERS_API_KEY` in the environment that runs the agent. `hwai` keeps its settings and saved key in `~/.headwaters/config.json`. `HEADWATERS_BASE_URL` points the CLI at another API host; it defaults to the live API, `https://api.headwaters.ai`.

## The skill, or the plugin

**Claude Code: install the plugin.** It is the skill and the hooks below, in one step:

```
claude plugin marketplace add Headwaters-AI/skill
claude plugin install headwaters-ai@headwaters-skill
```

**Codex: install the plugin** the same way. It is the skill and the hooks too:

```
codex plugin marketplace add Headwaters-AI/skill
codex plugin add headwaters-ai@headwaters-skill
```

Then run `/hooks` in Codex to review and trust the plugin's hooks: Codex runs no plugin hook until you do, and asks again when an update changes them.

**Any other agent: install the skill.** An agent that reads the open Agent Plugins format can also install the repo as a plugin; there it brings the skill, not the hooks.

```
npx skills add headwaters-ai/skill
```

`npx skills add` installs the skill only, never the hooks. In Claude Code, use the plugin instead.

## The hooks

The hooks keep an agent aware of its causal state. None of them ever blocks the agent.

| hook | what it does |
|---|---|
| session start | prints the tree of the directory's state, or says there is none |
| user message | prints the HUD, the state's three-line summary (`hwai state:hud`) |
| after a tool call | prints the HUD after an `hwai state:` write, or every 15 tool calls |
| stop | prints nothing unless the user turns it on with `hwai state:hud --stop on` |
| subagent stop | prints nothing unless the user turns it on with `hwai state:hud --stop on` |
| session end | releases the session's tasks (Claude Code only; in Codex, tasks expire after 30 minutes) |

`hwai state:hud off` silences the HUD in a directory, and `hwai state:hud auto` turns it back on.

**Claude Code:** the hooks come with the plugin (above). `npx skills add` does not install them.

**Codex:** the hooks come with the plugin (above), once you trust them with `/hooks`. Codex's sandbox needs network access for the CLI to reach the API: under `[sandbox_workspace_write]`, set `network_access = true`.

## Checking it works

In an empty project directory:

```
hwai state:create --use
hwai state:add "it works" "The CLI reaches the API" --kind goal
hwai state:get
```

The tree prints with one open goal.
