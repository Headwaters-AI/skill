---
name: refine
description: >
  Break a goal into sub-goals yourself and check the split with a decide query. Use when a goal
  is written but you do not yet know its conditions, when asked to plan, scope or break down work
  that matters, or when `hwai state:get` says a goal is not refined. Writing the sub-goals is
  free; each decide check is one short paid call.
---
# Refine

Refining a goal is your job. No command does it for you. You write what the goal needs under it: conditions that must all hold (AND), or routes of which one is enough (OR). A face checks the split; you decide when it is enough.

**Reads:** the goal and what relates to it in the causal state.
**Writes:** new premises under the goal (free), and a decision item in the log for each check (billed).

## Split the goal

1. The goal holds what is wanted and the conditions an authority set. Leave out instructions about your own work (where to save files, a spending limit for tools): a face reading the state would take them as conditions of the task.
2. Split a goal only when you cannot settle it in one step. Write the fewest sub-goals that together prove it, usually 2 to 5, each a claim that is true or false, narrower than its parent, with one check that would settle it.
3. Use AND when all are needed, OR when one is enough. A candidate under an OR must be enough on its own.

```bash
hwai state:add "<sub-goal>" "<what it is>" --and "<goal>"     # all are needed
hwai state:add "<route>" "<what it is>" --or "<goal>"         # one is enough
```

## Check the split with a decide query

Needs `hwai` 0.1.0 or later. Pick the face whose method fits the branch: `hwai face:list --for "<the branch, in plain words>"` ranks yours, and `--public` adds published ones. For an AND of X and Y under Z, ask it a yes or no: "If X and Y were both true, would Z necessarily be true?". A live run, on a dinner whose time and place were not yet written:

```bash
hwai maestro:decide --face @seed~operations-manager --causal-state <fs_...> --keys "the dinner is planned" \
  --question 'If "the menu" and "the guests" were both true, would "the dinner is planned" necessarily be true?'
```

```
Asking @seed~operations-manager. Decision model: jev-latest. This usually takes 10 to 20 seconds, sometimes a minute or more.
answer: yes 97.0%
  yes   97.0%  ###################
  no     3.0%  #
Read from fs_...: 7 premises, 0 log items, 506 tokens.
Written to its log: dec_...
```

- Each answer is written to the state's log.
- Go on only at p 0.9 or above. A pass lets you go on. It does not show the split is sufficient: this one passed with no time or place for the dinner, so read the goal and the authority's words for what the children leave out as well.
- Below 0.9, ask a second face the same question. If the two disagree, or both are unsure, treat it as a gap: add the missing condition or a test.
- To check for padding, ask "Is X needed?".
- A decide answer is a smell test, never evidence. Only a test with evidence verifies a premise.
- Each branch has its own task, so its best face can differ from the root's.

## Fix and mark

- Where a split is wrong, fix it: `hwai state:edit "<key>" --op and` or `--op or` when "all of these" and "one of these" are mixed up; `hwai state:edit "<key>" --and "<parent>"` moves a premise, keeping what is under it; a generic key gets renamed: `hwai state:edit "<key>" --key "<new key>"`.
- A premise you no longer need: delete it (`hwai state:delete "<key>"`). The log keeps it. Do not park it under another premise.
- Mark the goal complete when you judge the children are enough; the check is one input: `hwai state:edit "<goal>" --complete`. Changing a goal's value sets it back to incomplete.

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
- Free: every `hwai state:` command except `state:choices` and `state:decide`. Paid: those two, `maestro:*`, `face:compile` and style builds.
- Ask the account owner before anything that charges a card, publishes, deletes, revokes or closes.
<!-- /ystack:contract -->
