---
name: why
description: >
  Answer "why" and "where were we" from the record of a causal state, not from memory: what an
  authority said, what was proposed, what was decided and on what, which tests ran. Use for "why
  did we choose X", "why is this open", "who said that", "what changed", "catch me up", "where did
  we leave off", when picking up work in a directory that has `.headwaters/state`, and when writing
  a handoff or a summary of decisions. Read only and free.
---
# Why

A causal state keeps its own trail: every premise as written, every message, every proposal a face made and every decision, in order. Answer from that trail. Say what the record shows, mark your own inference as inference, and say what the record does not answer.

**Reads:** `hwai state:get`, `hwai state:items`, `hwai state:list`. **Writes:** nothing.

## Picking work up

```bash
hwai state:list --search "<words>"      # when the directory has no .headwaters/state yet
hwai state:use fs_...
hwai state:hud                          # three lines: the goal, how much is verified, the next step, who waits on what
hwai state:get                          # the whole graph and its last line
```

Start from the last line of `state:get`. It names the next thing to try and what would prove the goal.

## Why a premise is the way it is

```bash
hwai state:get "<key>"          # the premise, its branch, and every message linked to it in full
hwai state:get "<key>" --up     # the path from its root down to it: what it serves
hwai state:items                # the history: each write, decision and proposal, then the premises in force
hwai state:items --json         # the same, to search with a script
```

Read in this order:

1. **Whose words?** The messages linked to the premise. Words recorded with `--said` are an authority's. Anything else is an agent's note or a face's answer.
2. **Which candidates, and who proposed them?** The choices items name the face and the question.
3. **How were they ranked?** The decision items give the question, the options, the pick and the face. A rank says what was tried first; it is not why something is true.
4. **What settled it?** A test result with its evidence, or an authority's word. If neither is there, the premise is not settled, whatever was chosen.

## Answering

- Quote the record: the key, the words, the face, the test. Do not paraphrase an authority's words into something stronger.
- "The record does not say" is a full answer. Offer to ask, or to add the missing premise with the **state** skill.
- What a face held to be at work behind an answer is its cause. Call it the face's cause. It is a lead, not a proof.
- Nothing restores a causal state to an earlier point today: read the history and work from the graph in force.

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai state:get --help` lists `--log`.

- `hwai state:get --log` reads the event log (newest first; `--order asc` for oldest first, `--limit`, `--after`). Each entry has a type: a message, a premise change with what it was and what it reopened, a choices record, a decision, a tool result.
- `hwai state:get --keys "<key>" --graph` shows each premise with its **context**: the log items it was written from, by id. A premise's causes are its context. An option, a decision answer and a face's reply each carry a `why_` id.
- `hwai state:get --at <item id>` reads any part as it stood after that item: the answer to "what did we know when we chose".
- `hwai state:get --input` shows the exact text a model would read for the parts named.

**Next:** **check** to see whether the work is done; **state** to go on with it.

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
