# Quickstart

From nothing to a face's first choices, from the terminal. Follow the steps in order.

**Claude Code only:** right after the plugin or the skill is installed, its slash commands do not load until the session restarts. You cannot restart it yourself, so tell the user: *"Type `/exit`, then run `claude --continue` so the new skills load and we pick up where we left off."* Other agents load new skills without a restart.

**Website:** https://headwaters.ai · **API:** https://api.headwaters.ai (schema: https://api.headwaters.ai/openapi.json)

## 0. The plugin, or the skill alone: ask the user

Headwaters comes two ways. Before installing anything, explain the choice in a few sentences
and ask which they want. Use this section to answer their questions; it is the case for the
plugin, in terms you can pass on.

**What causal state is.** The task, kept outside your context as a tree: the goal at the root,
and under each premise what it rests on, joined by AND (all of these must hold) or OR (any one
will do). Tests and the user settle what is true, and a goal is proved once what it rests on is.
It lives on the server, so it survives the session, a context reset or a hand-off to another agent.

**Why it saves time and tokens.**
- Where the work stands is three lines (the HUD), not a reread of the conversation.
- The state says what is open next, what waits on the user and what waits on a test. You stop
  and ask only when something needs them, and keep going otherwise.
- A goal refined into small premises can be split up: each piece goes to the cheapest model
  that does it well, not the strongest model doing everything (the docs' "Dispatching
  intelligence" cookbook).
- What the proof settles stays settled: nothing is redone because it was forgotten.

**What the plugin adds (Claude Code).** The skill says how to use causal state; the plugin's
hooks keep it in front of you without being asked. They never block.

| when | what you see |
|---|---|
| session start | the directory's state as a tree, or that there is none |
| each user message | the HUD: the goal, how much is proved, the next step, what waits on whom |
| during long runs | the HUD again after a state write, or every 15 tool calls |
| when you stop | the state's last line |
| session end | your claims on the state are released |

Claude Code estimates its cost at about 260 tokens of context per session, plus the HUD's three
short lines when they show. `hwai state:hud off` silences it in a directory, and
`hwai state:hud auto` turns it back on. The stop hook prints nothing unless the user turns it on
with `hwai state:hud --stop on` (`--stop off` turns it off again). Some harnesses frame its message
as an alert ("Stop says: ..."): tell the user it is a summary of the state, not an error.

**The skill alone** works in any agent and costs nothing until it is used. Without hooks, run
`hwai state:hud` yourself at the start of each turn. In Codex, the plugin brings the hooks too;
the user trusts them once with `/hooks` (`SETUP.md`).

**Ask**, in your own words, for example: *"Headwaters comes as a plugin, the skill plus hooks
that keep the task's causal state in view (about 260 tokens per session), or as the skill alone.
With the plugin I always know where the work stands, what's next and what's waiting on you,
without being reminded. Which would you like?"*

Then install what they chose:

```
# the plugin (Claude Code): the skill and the hooks
claude plugin marketplace add Headwaters-AI/skill
claude plugin install headwaters-ai@headwaters-skill

# the plugin (Codex): the skill and the hooks; then trust the hooks with /hooks in Codex
codex plugin marketplace add Headwaters-AI/skill
codex plugin add headwaters-ai@headwaters-skill

# the skill alone (any agent)
npx skills add headwaters-ai/skill
```

## 1. Install or update the CLI

```bash
npm install -g @headwaters-ai/cli@latest
hwai --version
```

The same command installs the CLI or updates it.

## 2. Sign in, or sign up

Ask the user where they are starting from:

> To use Maestro you need a Headwaters account. Where are you starting from?
>
> A) I have an account, and I'll log in now (with a password, or by approving a code on the website)
> B) I have an API key, and I'll paste it
> C) I need an account: help me create one here
> D) I'll register at headwaters.ai myself and come back

Never ask for the user's password, and never put one on a command line: it would land in your transcript and the shell history.

**A (log in):** ask the user to run this in their own terminal. It asks for the password without showing it:
```bash
hwai account:login USERNAME_OR_EMAIL
```
Then check it worked:
```bash
hwai account:whoami
```

**Or sign in by code** (Connect and Pro). No password is typed anywhere, and you can run it yourself:
```bash
hwai account:login --device --no-browser
```
It prints a link and a short code, then waits up to 10 minutes. Show the user both, exactly as printed, and ask them to open the link and approve. The command finishes on its own once they do, and keeps the sign-in fresh for 30 days of use. This sign-in spends only the plan's allowance, never credits, so on Free it signs in but cannot run anything paid. It also cannot reach billing, API keys or closing the account: for `account:topup`, `account:plan` or `key:create`, the user signs in with the password.

**B (API key):**
```bash
hwai config:set api_key <key>        # or set HEADWATERS_API_KEY in the environment
hwai account:whoami
```

**C (sign up here):** ask which plan:

> There are three plans. Which fits you?
>
> A) **Free**: add credit to start, then everything is paid as it goes. No monthly fee. Good for trying it out.
> B) **Connect ($17/month)**: monthly allowances for compiling and for Maestro, and eligible chat models run on your linked ChatGPT plan. Anything past the allowances is paid as it goes.
> C) **Pro ($49/month)**: Connect with larger allowances.

Prices and allowances change: check `GET /v1/rates` before quoting them. Then ask the user to register in their own terminal. It asks for a password without showing it, and prints a checkout link:

```bash
hwai account:register --email USER_EMAIL --username USERNAME                  # Free
hwai account:register --email USER_EMAIL --username USERNAME --plan connect   # or --plan pro
```

The username is 3 to 32 characters: a lowercase letter, then lowercase letters, numbers or underscores. It becomes the owner name in every model string, `@username~face`, and it can never be changed, so help the user pick one they will keep. The password needs 8 to 64 characters, with an uppercase letter, a lowercase letter, a digit and a special character (such as `!`, `@`, `#` or `-`). If the checkout link could not be fetched, `checkout_url` is missing and `checkout_error` says why.

Ask the user to open the checkout link in their browser and pay. When they confirm:

```bash
hwai account:balance --json | jq '.is_active'
```

`true`: carry on. `false`: the payment may not have gone through; ask them to try the link again.

**D (sign up themselves):** ask them to register at headwaters.ai and come back with their login or an API key, or to approve a code (A).

## 3. A key for programs

```bash
hwai key:create --name "my-key"
```

A program or another agent uses it as `HEADWATERS_API_KEY`.

## 4. Your face

Every account already has a face of its own, aliased **`me`**. To build the user's own face, compile into `me` rather than creating another. For anyone else, create a face; see `FACES.md`.

## 5. Add a source, and compile

Decide first whether it is a **document** (one author's own writing) or a **thread** (a conversation, interview or transcript, where only one named speaker is the face). Every document needs a `--medium`, spelled exactly as `hwai media:list` names it (`essay`, `email`, `speech`, `lecture` and the rest; `other` when none fits), and, for a document, a `--perspective`: `first-person` (the default) for their own words, `third-person` for writing about them. Ask the user when you do not know; never guess. Sources are text: a talk or a video goes in as its transcript.

```bash
hwai face:compile me --file essay.txt --medium essay --perspective first-person
hwai face:compile me --file interview.txt --kind thread --face-speaker "Sam"
```

`hwai face:compile` waits for the compile to finish. If it times out, it exits with an error that says the compile is still queued or running; check it with `hwai face:compile:status`. A face runs at most 3 compiles at once, and more wait their turn.

## 6. Ask it

```bash
hwai maestro:choices --face @USERNAME~me --state "A startup offers me a lead role at a lower salary." \
  --question "Should I take the offer?"                       # the options the face would weigh
hwai maestro:choices --face @USERNAME~me --state "A startup offers me a lead role at a lower salary."   # the question it would ask
```

The options come strongest first, in the face's own terms. For a state longer than 14,000 tokens, or one your agent keeps building, use a causal state and name it with `--causal-state` (`STATES.md`).

## 7. Keep the state in view

So that you, and the next session, see where the work stands without having to remember to look:

1. **The hooks.** If the user chose the plugin in step 0, they are in. If they chose the skill alone in Claude Code, offer the plugin once more only if they ask how to keep the state in view. In Codex, the plugin brings them once the user trusts them with `/hooks` (see `SETUP.md`).
2. **Offer the status line** (Claude Code only; a plugin cannot set it). It shows the HUD in one line at the bottom of the terminal, for the user: it costs no tokens, since you never see it. With the user's OK, add this to `~/.claude/settings.json` (or a project's `.claude/settings.json`), merging with what is there:

```json
{
  "statusLine": {
    "type": "command",
    "command": "hwai state:hud --hook statusline",
    "refreshInterval": 30
  }
}
```

   It prints nothing when the directory has no state, or after `hwai state:hud off`. `refreshInterval` re-runs it every 30 seconds, so other agents' writes show while the session is idle.
3. **Offer a project note.** With the user's OK, append this to the harness's instruction file (`CLAUDE.md` for Claude Code, `AGENTS.md` for Codex and most others, `GEMINI.md` for Gemini CLI, `.cursor/rules/headwaters.mdc` for Cursor). Never overwrite the file, and keep the markers so the note is never added twice:

```markdown
<!-- headwaters:start -->
## Causal state (Headwaters)
This project keeps a causal state for long work (`.headwaters/state`).
- At the start of a session, run `hwai state:get` and pick up from its last line.
- For work with several steps, tradeoffs, or goals the user gave you, add the goal and refine it into sub-goals yourself before you start. Skip it for one-step tasks.
- When something happens (an answer, a test run, a new instruction), record it with `hwai state:add` or `hwai state:edit`.
<!-- headwaters:end -->
```

4. **If your harness keeps a memory,** save what you learned here that you would otherwise have to ask again: the username, the faces and what each is for, any budget the user set. Don't save instructions to use Headwaters; the note and the hooks do that.

## What's next

- **Steer a decision:** `hwai maestro:decide --face @USERNAME~me --state "…" --question "…"`.
- **Steer a reply:** `hwai maestro:chat --face @USERNAME~me` with any chat model as the decoder.
- **More faces, and finding public ones:** `FACES.md`.
- **Work on a task as a proof:** `STATES.md`.
- **Connect ChatGPT** (Connect or Pro): `hwai account:connect openai`.
