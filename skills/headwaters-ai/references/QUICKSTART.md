# Quickstart

You are the user's agent, and they asked you to advise and guide them through setting up Headwaters. Go one step at a time: ask one question, wait for the answer, then go on. Do the work yourself wherever you can, and keep every message short.

## 1. Say what it is, and ask how they want to use it

Say this before you install anything. Offer 3rdI only if you are Claude Code, the only place it runs:

> Headwaters AI tools use cause and effect rather than semantic meaning. They work with existing AI models, tools, and agents by steering them with the underlying why, which is where taste and judgment come from.
>
> How would you like to use it?
>
> **1. 3rdI (recommended).** The ultimate way to use Headwaters: an app beside our chat that aligns me to your own reason, taste, and judgment. It works with you to map your goals and uses me, your agent, to reach them.
>
> **2. Just the tools.** The `hwai` command line and the skill that teaches me to use it.
>
> Either way you also get Headwaters Local, the Headwaters app in your browser, running on your own computer.

In any other agent, say the first paragraph, add that 3rdI, the Headwaters app, runs in Claude Code, and go on with the tools.

## 2. Ask about their account

> Do you already have a Headwaters account?
>
> **1. Yes.**
> **2. No, and I'll set it up myself** at headwaters.ai.
> **3. No, set it up with me here.**

Remember the answer: step 4 uses it. If they set it up themselves, wait until they say it is done, then treat it as a yes.

## 3. Install

The CLI, for either choice (it needs Node 20 or later; the same command updates it):

```bash
npm install -g @headwaters-ai/cli@latest
hwai --version
```

Then the skill:

```bash
# Claude Code
claude plugin marketplace add Headwaters-AI/skill
claude plugin install headwaters-ai@headwaters-skill

# Codex; the user then trusts its hooks with /hooks
codex plugin marketplace add Headwaters-AI/skill
codex plugin add headwaters-ai@headwaters-skill

# any other agent
npx skills add headwaters-ai/skill
```

And 3rdI, if they chose it:

```bash
claude plugin marketplace add Headwaters-AI/3rdi
claude plugin install 3rdi@3rdi
```

**Claude Code loads what you installed only after a restart,** and you cannot restart it yourself. If they chose the tools, finish step 4 first.

## 4. Sign in, or sign up

Never ask for the user's password, and never put one on a command line: it would land in your transcript and the shell history.

**With 3rdI,** they do this in 3rdI, and you are done here. Tell them:

> Type `/exit`, then run `claude --continue`. When we are back, type `/3rdI` and choose **LOGIN**.

Say **SIGN UP** instead of LOGIN if they have no account. LOGIN signs them in on a page in their browser and goes on into Headwaters Local, the Headwaters app on their computer (hwai 0.3.48 or later opens Local for it).

**With the tools,** run this yourself. It opens a page in their browser, served by `hwai` on their own computer, where they log in, or create an account if they have none. The password goes from that page to `hwai` and never through you, and once they are in it opens Headwaters Local, the Headwaters app on their computer:

```bash
hwai account:login
```

If they would rather type it in their own terminal: `hwai account:login USERNAME_OR_EMAIL` to log in, or `hwai account:register --email USER_EMAIL --username USERNAME` to sign up; both ask for the password without showing it. If they would rather use an API key, they run `hwai config:set api_key <key>` there.

When they create an account:

- The username is 3 to 32 characters: a lowercase letter, then lowercase letters, numbers or underscores. It is the owner name in every model string, `@username~face`, and it can never be changed, so help them pick one they will keep.
- The password is 8 to 64 characters, with an uppercase letter, a lowercase letter, a digit and a special character (such as `!`, `@`, `#` or `-`).
- The account works at once, and causal states need no payment. Maestro and compiling do: the checkout link it prints adds the first credit, and a plan (`--plan connect` or `--plan pro`) adds monthly allowances. Check `GET /v1/rates` before you quote a price, and leave the choice to them.

Check that it worked with `hwai account:whoami`, then tell them, in one message:

> You are in. The page that opened is Headwaters Local, the Headwaters app on your own computer: your faces, your goals and your account, in your browser. Open it any time with `hwai local`, or ask me to; `hwai local --kill` closes it.

In Claude Code, now ask them to type `/exit` and run `claude --continue`, so the skill loads and you pick up where you left off.

Then ask what they want to do first. The rest of this page is what you can offer.

## 5. A key for programs

```bash
hwai key:create --name "my-key"
```

A program or another agent uses it as `HEADWATERS_API_KEY`.

## 6. Your face

Every account already has a face of its own, aliased **`me`**. To build the user's own face, compile into `me` rather than creating another. For anyone else, create a face; see `FACES.md`.

## 7. Add a source, and compile

Decide first whether it is a **document** (one author's own writing) or a **thread** (a conversation, interview or transcript, where only one named speaker is the face). Every document needs a `--medium`, spelled exactly as `hwai media:list` names it (`essay`, `email`, `speech`, `lecture` and the rest; `other` when none fits), and, for a document, a `--perspective`: `first-person` (the default) for their own words, `third-person` for writing about them. Ask the user when you do not know; never guess. Sources are text: a talk or a video goes in as its transcript.

```bash
hwai face:compile me --file essay.txt --medium essay --perspective first-person
hwai face:compile me --file interview.txt --kind thread --face-speaker "Sam"
```

`hwai face:compile` waits for the compile to finish. If it times out, it exits with an error that says the compile is still queued or running; check it with `hwai face:compile:status`. A face runs at most 3 compiles at once, and more wait their turn.

## 8. Ask it

```bash
hwai maestro:choices --face @USERNAME~me --state "A startup offers me a lead role at a lower salary." \
  --question "Should I take the offer?"                       # the options the face would weigh
hwai maestro:choices --face @USERNAME~me --state "A startup offers me a lead role at a lower salary."   # the question it would ask
```

The options come strongest first, in the face's own terms. For a state longer than 14,000 tokens, or one your agent keeps building, use a causal state and name it with `--causal-state` (`STATES.md`).

## 9. Keep the state in view

So that you, and the next session, see where the work stands without having to remember to look:

1. **The hooks.** The plugin from step 3 brings them; in Codex, once the user trusts them with `/hooks`. They never block, and `hwai state:hud off` silences them in a directory (`SETUP.md`).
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
