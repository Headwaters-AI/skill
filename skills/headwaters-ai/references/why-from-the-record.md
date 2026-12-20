# Why, and where were we: answer from the record

A causal state keeps its own trail: every premise as written, every message, every proposal a face made and every decision, in order. Answer "why did we choose this", "who said that", "what changed" and "catch me up" from that trail, never from memory. It reads only, and costs nothing.

## Picking work up

```sh
hwai state:list --search "<words>"      # when the directory names no state yet
hwai state:use fs_...
hwai state:hud                          # the goal, how much is verified, the next step, who waits on what
hwai state:get --synopsis               # each goal, the facts, and what can be worked on now
```

Start from the last line of `hwai state:get`: it names the next thing to try and what would prove the goal.

## Why a premise is the way it is

```sh
hwai state:get "<key>"                  # the premise, its branch, and every message linked to it
hwai state:get "<key>" --up             # the path from its root down to it: what it serves
hwai state:get --keys "<key>" --graph   # each premise with its context: the log items it was written from
hwai state:get --log                    # the log, newest first (--order asc, --limit, --after to page)
hwai state:get --at <log item id>       # the parts as they stood after that item: what we knew when we chose
```

Read in this order:

1. **Whose words?** Words recorded with `--said` are an authority's. Anything else is an agent's note or a face's answer.
2. **Which candidates, and who proposed them?** The choices items name the face and the question.
3. **How were they ranked?** The decision items give the question, the options, the pick and the face. A rank says what was tried first; it is not why something is true.
4. **What settled it?** A test result with its evidence, or an authority's word. If neither is there, the premise is not settled, whatever was chosen.

## Answering

- Quote the record: the key, the words, the face, the test. Never paraphrase an authority's words into something stronger.
- "The record does not say" is a full answer. Offer to ask, or to add the missing premise.
- What a face held to be at work behind an answer is the face's cause: a lead, not a proof.
- Nothing restores a state to an earlier point: read it as it stood with `--at`, and work from the graph in force.
