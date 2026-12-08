---
name: cascade
description: >
  Chain virtual models: choices proposes the options, a decision ranks them, chat writes the
  result, each steered by a face. Also how to name a virtual model (`@owner~face:maestro-1/<decoder>`),
  which decoder fits which job, the two encoder speeds, and how to choose and escalate between
  small and large decoders. Use when a task needs options found and then picked, when building
  an autonomous pipeline or agent node from those steps, when asked which decoder or model string
  to use, or when an answer is unsettled and you wonder whether to escalate.
---
# Cascade

Every call names one complete virtual model: a face, the encoder and a decoder. The decoder sets the shape of the answer, the face sets whose judgement steers it. A cascade chains them so each step's output is the next step's input.

**Reads:** what you send. **Writes:** nothing on its own; inside a causal state, `state:choices --rank` writes both steps for you. Every step is a paid call.

## Model strings

```
@owner~face:maestro-1/<decoder>
(@owner~a | @owner~b):maestro-1/<decoder>
```

- Every face is written with its owner, your own too (`hwai account:whoami` gives your username). A bare `@face` is refused. When code names a face, find out whose it is or ask; if you cannot ask now, put the question where the account owner will see it (your reply, or a questions file), not only in a code comment.
- `maestro-1` is the default encoder. `maestro-1-fast` (`--fast`) answers sooner at ten times the price: use it only when latency matters more than cost.
- Faces compose with `|`, `&`, `-` and `^`; the **groups** skill has the rules.

## The decoders

| Decoder | Command | You send | You get | Mode |
|---|---|---|---|---|
| `choices` | `hwai maestro:choices` | prose, at most 3,000 tokens, and a question or none | the few options worth weighing, strongest first; or the question the face would ask | finding options |
| a decision model | `hwai maestro:decide` | prose and typed questions (yes or no, a choice, a score), at most 10 with a face | a probability for each answer, and the top one | ranking |
| a chat model | `hwai maestro:chat` | messages | the chat model's reply in its own words | writing |

`hwai models:list --kind decision` and `hwai models:list --kind chat` list what you can name, with prices. `jev-latest` is the default decision model.

## The chain

```bash
hwai maestro:choices --face @owner~home-cook \
  --state "Dinner for six on Friday. One guest is vegan, one has a nut allergy." --question "Which menu?" --json
hwai maestro:decide --face @owner~home-cook \
  --state "Dinner for six on Friday. One guest is vegan, one has a nut allergy." --question "Which menu?" \
  --option curry="curry, quinoa salad, sorbet" --option pie="mushroom pie, garlic bread, brownies"
hwai maestro:chat --face @owner~home-cook --decoder <chat model> \
  -m "The menu for Friday is curry, quinoa salad and sorbet. Write the invitation, naming what each guest can eat."
```

- The option names from choices go straight into the decision as `--option name="<its sentence>"`.
- The same options can rank differently under another face: the face you pick decides the route. Say which face ranked them.
- When a step names a premise of a causal state, write its key as `[[key]]` in the text: `--state "Under [[the menu]] two menus are proposed; [[the guests]] lists one vegan and one nut allergy."`.
- Inside a causal state, `hwai state:choices "<premise>" --face @owner~alias --rank` runs the first two steps and keeps the ranking on the candidates.
- A rank is the order to test in. Test the top option before it counts (the **state** skill).

## Choosing

Choose in this order:

| Axis | Choice | What decides it |
|---|---|---|
| shape | choices, a decision, or chat | options to consider, a number to act on, or words to show |
| face | which face, or which combination | whose judgement the work needs |
| decoder size | a small, cheap model or a large one | how hard the judgement is, and what it is worth |
| context | each model's limit (`GET /v1/rates`) | a hard rule: what does not fit goes to another model |
| encoder speed | `maestro-1` or `maestro-1-fast` | latency against price |

- **Start small, escalate when unsettled.** Send each call to the cheapest pairing that might do. Escalate only when the answer is unsettled: a yes or no near 0.5, or no option above 0.6.
- **Measure, do not assume.** Run the same input through two pairings and read both outputs side by side. Counts are not quality. Keep what you learn as lessons (the **dispatch** skill).
- **How long,** roughly: choices 5 to 25 seconds, a decision 10 to 25, a short chat reply under 10.

## In a program

Each stage takes text and returns text or numbers, so one can be swapped without touching the rest. `references/nlsp.md` wires the three as an autonomous circuit over the HTTP API, with gating and feedback.

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai maestro:choices --help` lists `--causal-state`.

- Each step can be sent parts of a causal state with `--causal-state fs_...` and **always a part flag** (`--keys "<a>,<b>"`, `--query "<text>"`, `--graph`, `--log`, `--synopsis`); the id alone is refused. Each step's record lands in that causal state's log with an id (`opt_...`, `dec_...`), so the chain can be read back step by step.
- To carry a choice into a premise, write the premise and reference the option: `--context opt_...`.

**Next:** **choices** and **decide** for each step in detail; **chat** for the last; **state** to test what came out.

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
