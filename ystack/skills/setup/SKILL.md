---
name: setup
description: >
  Install and sign in to Headwaters: the `hwai` CLI, an account, an API key, plans, credit and cost.
  Use when `hwai` is not found or is older than 0.0.10, when a call answers 401 (not signed in) or
  402 (no credit, or a key over its cap), when someone asks to set up or update Headwaters, to
  create or cap a key, or what something costs. Also for installing ystack and turning its skills
  on and off.
---
# Setup

**Reads:** `hwai --version`, `hwai account:whoami`, `hwai account:balance`, `hwai config:show` (credentials come back masked).
**Writes:** `~/.headwaters/config.json` through the CLI. Never write a key or a password into a file, a command line you echo, or a reply.

## The CLI

```bash
npm install -g @headwaters-ai/cli@latest    # installs or updates; Node 20 or later; the command is hwai
hwai --version                              # ystack is written against 0.0.10
```

`HEADWATERS_BASE_URL` points the CLI at another API host; it defaults to the live API.

## Signing in

The account owner signs in. You never see a password and never put one on a command line.

```bash
hwai account:login --device                 # prints a link and a code to approve on the website (Connect and Pro)
hwai account:login <username or email>      # the account owner runs it: it asks for the password, hidden
hwai account:register --email <email> --username <name> --plan free   # a new account; the account owner runs it
hwai account:whoami                         # who is signed in, and the username faces are written with
hwai account:logout
```

You may run `account:login --device` yourself and show the link and the code it prints. A `--device` sign-in spends only the plan's allowance, never credit, and waits for the reset when that runs out (429). Billing, keys and closing the account refuse it: for those the owner signs in with the password.

For programs and agents, a key:

```bash
hwai key:create --name "<what it is for>"                 # saved as api_key in ~/.headwaters/config.json
hwai key:create --name "<name>" --budget 5                # capped at 5 USD of credit
hwai key:create --name "<name>" --face <alias>            # limited to that face
hwai key:list
hwai key:edit <KEY_ID> --budget <usd>
```

Or the environment that runs you sets `HEADWATERS_API_KEY`. A key's budget caps what it spends from credit; use covered by a plan's allowance does not count against it. The smallest cap is one cent.

## Plans and cost

- **Free** pays as you go, with no monthly fee. **Connect** and **Pro** add monthly allowances for compiling and for Maestro, and can run eligible chat models and style builds on a linked account (`hwai account:connections`).
- Building and reading a causal state is free. Choices, decisions and chat are billed on what the encoder reads, plus the decoder's own price for decisions and chat. Compiling is billed per source token.
- `hwai models:list` and `hwai account:llm-costs` give current prices; `hwai account:balance`, `hwai account:usage` and `hwai account:subscription` give what is left and what went where.

**Ask the account owner first, every time,** before `account:topup`, `account:activate --plan <plan>`, `account:plan <plan>` (each charges a card), `key:revoke` (whatever uses the key stops) and `account:cancel`.

## When a call is refused

- **401**: not signed in, or the key is wrong. Check `hwai account:whoami`.
- **402**: a paid call was refused. Read the message. A new account with no credit gets it on every paid call: the account owner adds credit. A key over its own cap gets it too, and there more credit does not help: raise the cap with `hwai key:edit <KEY_ID> --budget <usd>`. Free causal state reads and writes still work.
- **409**: choices or a decision on a face with nothing compiled, or a face that is busy.
- **429**: a limit was reached. The message says when it resets.
- **503**: try again after the wait it names.

## Installing ystack, and turning skills on and off

Ask the account owner which they want, in a sentence each: the **plugin** (the skills, plus optional hooks that keep the causal state in view, about 260 tokens a session), or the **skills alone** (any agent, nothing until used).

- **Claude Code, as plugins:** `claude plugin marketplace add <the ystack folder or repo>`, then `claude plugin install ystack@ystack`, and for the hooks `claude plugin install ystack-hud@ystack`. New skills load only in a new session: tell the owner to type `/exit` and run `claude --continue`. `claude plugin disable ystack@ystack` (or `ystack-hud@ystack`) switches a whole plugin off. One skill: the `/skills` menu, or `"skillOverrides": {"<skill name>": "off"}` in `.claude/settings.json`.
- **Any agent, with the `setup` script in the ystack folder:** `./setup --host codex`, `./setup --dir <skills folder>`, then `--pack lean|full`, `--with voice,groups`, `--without dispatch,api`, `--only state,check`, `--status`, `--uninstall`.
- **The hud only:** `hwai state:hud off` in a directory silences it there; `hwai state:hud auto` brings it back.

If your harness keeps a memory, save what you would otherwise ask again: the username, the faces and what each is for, any budget the owner set.

## Checking it works

```bash
hwai state:create --use
hwai state:add "it works" "The CLI reaches the API" --role goal
hwai state:get
```

One open goal prints. `hwai state:close` ends that causal state for good, so ask before you run it.

**Next:** the **state** skill for real work, the **faces** skill to find or make a face.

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
