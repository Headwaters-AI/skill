---
name: choices
description: >
  At a fork, ask a face which few options are worth weighing, or which question it would ask
  (`hwai maestro:choices`, `hwai state:choices`). Use when the next moves are not obvious and
  nothing lists them: which lead to follow first, how to read an ambiguous request, what to ask
  before starting, what to try when stuck, which candidates to put under an OR premise. One short
  paid call, about 10 to 30 seconds. Not for ranking options you already have: that is decide.
---
# Choices

Choices narrows an open space to the few options a point of view finds viable, strongest first, each a short name and a sentence. A face may propose only one: that is an answer, not a failure. Leave the question out and the face proposes the question it would ask.

**Where it shines.** Choices is a cheap, fast brainstorm of competing approaches, for hairy problems with no single right answer: the options that trade off against each other, on a Pareto frontier. It can be used in other ways, and with no question it gives the question a face would ask first. It is not for listing the parts a goal needs: that is refining, and it is yours (the **refine** skill). When an option's specifics must be correct (a named construction, theorem, product or figure), treat the option as a direction only and get the specifics from a face in chat on a strong chat decoder: choices is fast, and can attach confident but wrong names to a sound direction.

**Who does what.** You manage the causal state: you plan, refine, record evidence and keep it honest. The server keeps status honest, from the formula and the tests. A face gives a point of view, decide gives a quick, cheap decision, and choices gives the question a face would raise, or the question and its options.

**Reads:** what you send, or inside a causal state the premise and what it reads.
**Writes:** nothing on its own; inside a causal state, the candidates under the premise and a choices item in the history.

## On its own

```bash
hwai maestro:choices --face @owner~alias --state "<what is the case, in prose>" --question "<the fork>"
hwai maestro:choices --face @owner~alias --state "<an unclear request and what surrounds it>"     # the face proposes the question
hwai maestro:choices --face @owner~alias --state-file notes.txt -q "<the fork>" --max-choices 3 --json
```

- One question needs no causal state: a single call is a quick sounding board. Read the options and act on them yourself.
- `--state` is prose, at most 3,000 tokens. Could a sharp colleague, shown only this text and this question, answer quickly? If not, fix the text first. Say who said what, use names and not raw ids, and keep every part relevant.
- Every face is written with its owner, yours too: `@<your username>~alias` (`hwai account:whoami` gives the username). `"(@a~x | @b~y)"` composes two.
- `--fast` answers sooner at ten times the price.
- Find a face with `hwai face:list --for "<the judgement you need>"`. Even a weakly fitting face gives one view worth having: use it and say how well it fits.

## Inside a causal state

```bash
hwai state:choices "<the open premise>" --face @owner~alias --question "<which ...?>"
hwai state:choices "<the open premise>" --face @owner~alias --rank      # then rank them, as decide does
hwai state:choices "<the open premise>" --face @owner~alias --max 4
```

The candidates are written under the premise as OR candidates. The face sees the premise and what it reads through `--on`, so link the facts it needs before you ask. With a single candidate, `--rank` stops with exit code 1 and charges nothing for the ranking: test that candidate as it is.

## Reading the answer

- The first option is the face's lead, not a verdict. Check each option's facts against what you know.
- Read each option's sentence, not only its name.
- An option is a lead. It becomes true only through a test or an authority's word.
- To widen the search, ask faces that sit far apart the same question, keep which face proposed which option, then hand the pool to the **decide** skill under a face that proposed none of it.

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai maestro:choices --help` lists `--causal-state`.

- `hwai maestro:choices --face @owner~alias --causal-state fs_... --keys "<key>" --question "<the fork>"` sends parts of a causal state beside `--state`. **Always pass a part flag** (`--graph`, `--log`, `--query "<text>"`, `--keys "<a>,<b>"`, `--synopsis`): the id alone is refused. With a causal state sent, `--state` may be left out.
- The choices record is written into that causal state's log, each option with an `opt_` id and a `why_` id. To turn an option into a premise, write the premise yourself and reference the option: `hwai state:add "<key>" "<value>" --or "<parent>" --context opt_...`.
- `hwai state:choices` and `hwai state:decide` send the premise and what relates to it, and take `--graph`, `--log`, `--query`, `--keys` and `--synopsis` to widen that.
- Own input rises to 14,000 tokens. A graph too large for the call is refused with 413: ask for `--keys` or `--query` instead of `--graph`.
- Read `hwai state:get --keys "<key>" --input` first to see the exact text the face will read.

**Next:** **decide** to rank the options; **state** to write the one you will test.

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
