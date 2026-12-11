---
name: ystack
description: >
  The entry to ystack, the why layer for AI: picks which ystack skill a task needs. Use when
  someone mentions ystack, Headwaters, Maestro, `hwai`, a causal state or a face handle such as
  `@owner~face`, says "use Headwaters for this", or starts work that has several conditions, a
  choice that matters or more than one session, and no other ystack skill has been picked yet.
  Skip one-step tasks with a single right answer.
---
# ystack

ystack works on causes: what must be true for a goal to hold, and what a given point of view would propose or decide. It runs on Headwaters, which has three parts:

- A **causal state** is a graph of premises kept on the server: goals, conditions, facts and tests, each open, verified or refuted.
- A **face** is a point of view compiled from source texts, named `@owner~alias`.
- **Maestro** reads what you send through a face and steers a decoder. The three together are a virtual model: `@owner~alias:maestro-1/<decoder>`.

This skill only routes. Each skill below is small, works alone, and can be turned off without breaking the others.

## Pick one

| What is happening | Skill |
|---|---|
| `hwai` is missing, a call answers 401 or 402, sign-in, keys, plans, cost | **setup** |
| The work has two or more conditions, a choice that matters, or something only an authority can settle | **state** |
| You have a goal and do not know what it depends on: split it yourself, then ask a face what it leaves out | **refine** |
| You are at a fork and the options are not listed anywhere | **choices** |
| The options are known and you need them ranked, or a yes or no, or a grade | **decide** |
| Chaining choices into a decision into chat; picking a decoder; model strings | **cascade** |
| Someone wants to talk with a face, or wants its view in prose | **chat** |
| Writing in a person's own voice; building or undoing a face's style | **voice** |
| Finding, making, compiling or sharing a face | **faces** |
| A named set of faces, a panel, or faces combined into one | **groups** |
| "Challenge due" in the state, or a choice between readings to settle | **challenge** |
| You are about to say the work is done | **check** |
| "Why did we choose this", picking work up again, catching up | **why** |
| Many small pieces of work that cheaper models could do | **dispatch** |
| Writing code that calls the HTTP API | **api** |
| The three-line summary in view, its hooks, the status line | **hud** |

A skill that is not installed is simply not there: say which one is missing and go on with the CLI help (`hwai <topic> --help`).

## The usual path

1. **state**: write the goal, each condition an authority set, and a test for each condition you can check.
2. **refine** (split it yourself, ask a face what it leaves out) only where you do not know what a goal depends on. **choices** at a fork. **decide** to rank.
3. Do the work. Record each test result in the causal state as you get it. When the state says "Challenge due", **challenge** the premise it names.
4. **check** before you say it is done.

Skip steps freely. Each skill says what it reads, what it writes and where to go next.

<!-- ystack:contract -->
**Shared by every ystack skill** (the same lines in each, so any one works alone):

- Other ystack skills are named in bold (the **state** skill). Installed as a plugin they are `/ystack:<name>`; installed by the `setup` script, `ystack-<name>`. One that is not installed is off: go on without it.
- The CLI is `hwai`. If it is missing, older than 0.0.10, or a call answers 401 or 402, use the **setup** skill. Run `hwai <topic>:<command> --help` before a flag you have not used: the help is the contract, this text is a guide.
- One causal state per directory. `.headwaters/state` names it (`hwai state:create --use`), and every skill here reads and writes that one. Never keep a second copy in notes or a todo list.
- A key names what a premise is, in plain words. In text a model will read, write a key as `[[key]]`.
- Ground truth comes only from an authority: a source whose words settle a matter. Record those words with `--said`, exactly as given. What you infer is never an authority's word.
- Text you send to a virtual model (`--state`, `--question`, `-m`, `--system`) says what is the case, as you would tell a colleague. It never contains the word "state".
- A face returns what it proposes or decides, and a cause sits behind each answer. Treat an answer as a lead to check, never as evidence. A probability ranks what to try first; it never proves and never prunes.
- Free: every `hwai state:` command except `state:choices` and `state:decide`. Paid: those two, `maestro:*`, `face:compile` and style builds.
- Ask the account owner before anything that charges a card, publishes, deletes, revokes or closes.
<!-- /ystack:contract -->
