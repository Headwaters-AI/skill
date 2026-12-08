---
name: refine
description: >
  Break a goal in a causal state into what it depends on, through a face, with `hwai state:refine`.
  Use when a goal is written but you do not yet know its conditions, when asked to plan, scope or
  break down work that matters, or when `hwai state:get` says a goal still needs refining. Paid
  and slower than writing premises by hand, so use it where judgement is needed, not for
  conditions an authority already listed.
---
# Refine

Refining a goal writes what it depends on under it: conditions that must all hold (AND), meanings or routes to pick from (OR), a test, or a question only an authority can answer. A face proposes; judges check each proposal; a gap check adds what was left out.

**Reads:** the goal and what it reads in the causal state. The face sees only that, so link the facts it needs first (`--on`).
**Writes:** new premises under the goal, the proposals (choices items) and the judgements (decision items).
**Costs:** a fixed loop of billed choices and decision calls per level. It prints how many it made. Half a minute to a few minutes a level.

## Before you run it

1. The goal holds what is wanted and the conditions an authority set. Leave out instructions about your own work (where to save files, a spending limit for tools): refine would read them as conditions of the task.
2. Pick a face that fits the goal well: `hwai face:list --for "<the goal, in plain words>"` ranks yours, and `--public` adds published ones. A poorly fitting face splits a goal along the wrong lines. If the best fit is weak, use the **faces** skill to make one, or write the conditions by hand with the **state** skill.
3. Conditions an authority already listed go in by hand, free. Refine what is left.

## Run it

```bash
hwai state:refine "<goal>" --face @owner~alias               # one level
hwai state:get                                               # read what it wrote
hwai state:refine "<a sub-goal>" --face @owner~alias         # then the branches that need it, one at a time
hwai state:refine "<goal>" --face @owner~alias -r --depth 2  # or a whole branch: every level is billed
```

Each branch has its own task, so its best face can differ from the root's.

## Read what it wrote

Refine is only as good as what the causal state told it. Check every split against the task:

- delete what does not belong (`hwai state:delete "<key>"`) and add what is missing (`hwai state:add`);
- `hwai state:edit "<key>" --op and` or `--op or` when it mixed up "all of these" with "one of these";
- `hwai state:edit "<key>" --and "<parent>"` moves a premise, keeping what is under it;
- a key that came back generic gets renamed to what it is: `hwai state:edit "<key>" --key "<new key>"`.

Refine marks a goal complete when its judges find the conditions enough. When you shape a goal by hand, mark it yourself, and only after checking: `hwai state:edit "<goal>" --refinement complete`. Changing a goal's value sets it back to incomplete.

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai state:edit --help` lists `--complete`.

Refine then sends the goal and what relates to it as a causal state, and its own yes or no checks are kept in the log, marked, so a model that reads the log is not shown them. Completeness is marked with `--complete` and no longer affects whether a goal reads verified, so read the split before you trust a verified goal.

**Next:** **choices** for candidates under an OR premise; **decide** to rank them; **state** to record test results; **check** before you report.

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
