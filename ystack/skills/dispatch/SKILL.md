---
name: dispatch
description: >
  Send small, well-defined pieces of work to the chat model that suits each, and keep what you
  learn about which model did well. Use when a task has many similar small pieces (labelling,
  rewriting, extracting, summarising), when asked to cut cost or use cheaper models, when asked
  "which model should do this", or to build a dispatcher face from lessons. Optional: off by
  default in the lean install.
---
# Dispatch

Once a goal is broken down, many of its leaves are small jobs. A decision under a dispatcher face says which model each should go to; you send it, check what comes back, and write down what you learned.

**Reads:** `hwai models:list --kind chat`, the leaves of the causal state. **Writes:** notes on leaves, a lessons file in the project, and your own dispatcher face. Each decision and chat call is paid.

## Route a piece

```bash
hwai models:list --kind chat
hwai maestro:decide --face @head~dispatcher --state "<the piece of work, in a line or two>" \
  --question "Which model should this piece of work go to?" \
  --option "<model>" --option "<model>" --option "<model>"
hwai maestro:chat --face @owner~<a face that fits the work> --decoder "<the model it picked>" -m "<the piece of work>" --max-tokens 2000
hwai state:edit "<leaf>" --note "<model>: <how it went>"
```

- `@head~dispatcher` is published. Put a cheap model and a strong one on the shortlist, so the answer can say when a piece needs the strong one.
- A chat model returns text only. Send only pieces whose whole input fits in the message, and apply the output yourself. Keep the hard parts.
- Check every piece that comes back before it counts. A dispatched answer is a lead until a test in the causal state passes on it.
- Shape the graph with your strongest model: breaking the goal down is where judgement matters most. Dispatch the leaves, not the split.
- With several agents, give each its branch first: `hwai state:claim "<key>" <name>`.
- For a long output pass `--max-tokens`, and split a big batch into a few calls.

## Keep your own dispatcher

After you have read the results, write each lesson in the first person, what the work was and what you learned, in a file kept with the project:

```
<the kind of work and its size>: <model> <what it did well or badly, with a count>. I <what I will do next time>.
Ticket labels, 40 tickets: <model> labelled 38 of 40 correctly in one batch and missed two urgent ones. I send labelling to it and check urgency myself.
```

```bash
hwai face:create --name "My dispatcher" --alias dispatcher --description "Which model my work should go to, from what I have seen"   # once
hwai face:compile dispatcher --file dispatch-lessons-<date>.md --medium other
hwai maestro:decide --face "(@<username>~dispatcher | @head~dispatcher)" --state "<the piece>" --question "Which model should this piece of work go to?" --option "<model>" --option "<model>"
```

Each compile adds its file as a new source, so compile only the new lessons each time, and keep the full list in one file for you to read. A lesson comes from a run you read, never from a guess.

- **Seed it** from a published dispatcher (`hwai face:list --public --search "dispatch" --sort usage`), and write what is reported about a model as a lesson marked "Reported, not yet seen in my runs", so your own results can overrule it.
- **Leave a pointer:** a note in the causal state saying where the lessons file and your dispatcher are, so the next session finds them.
- **Check it** from time to time against how its picks turned out.

**Next:** **check** before the dispatched work counts as done.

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
