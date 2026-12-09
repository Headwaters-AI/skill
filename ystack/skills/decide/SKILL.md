---
name: decide
description: >
  Ask what a face would decide when the options are known: rank options, answer a yes or no, or
  place something on a graded scale, as a probability for each answer (`hwai maestro:decide`,
  `hwai state:decide`). Use to rank candidates before testing them, to route work, to guess what
  a named point of view would pick, to run a panel of faces on one question, or when someone says
  "what would X choose". Not for finding options: that is choices.
---
# Decide

A decision returns a probability for each answer, as this face judges it, and the top answer. It ranks. It never proves and never prunes: the top candidate is the next to try, and only a failed test or an authority refutes one.

**Reads:** what you send, or inside a causal state the premise and its candidates.
**Writes:** nothing on its own; inside a causal state, the ranking on each candidate and a decision item in the history.

## On its own

```bash
hwai maestro:decide --face @owner~alias --state "<what is the case>" \
  --question "<which one?>" --option a="<what a means>" --option b="<what b means>" --option c="<what c means>"
hwai maestro:decide --face @owner~alias --state "<what is the case>" --question "<a yes or no question?>"
hwai maestro:decide --face @owner~alias --state-file notes.txt --question "<how much?>" \
  --level "<lowest>" --level "<middle>" --level "<highest>"
hwai maestro:decide --face @owner~alias --state-file notes.txt --questions-file questions.json --json
```

- `--option` makes the question a choice (at least two), `--level` a score (2 to 10, lowest first), and neither a yes or no. `--type noul|choice|score` says it outright; `noul` is the name for a yes or no and is not a typo.
- Write each option as `name="description"`. The description is what the answer is judged against, so make it specific ("declines to sign", not "no"), and keep options mutually exclusive: the probability is split among them.
- One judgement per question. With a face, at most 10 questions a request.
- `--decoder` names the decision model (default `jev-latest`; `hwai models:list --kind decision` lists them). `--fast` answers sooner at ten times the price.
- The face needs something compiled.

## Inside a causal state

```bash
hwai state:add "<option a>" "<what it is>" --or "<the premise>"      # each known option, as a candidate
hwai state:add "<option b>" "<what it is>" --or "<the premise>"
hwai state:edit "<the premise>" --refinement complete                 # once every option is in
hwai state:decide "<the premise>" --face @owner~alias
```

The ranking is written on each candidate, naming the decision it came from. `hwai state:get` then shows the candidates highest first and names the next to try.

## The decide check

Needs `hwai` 0.1.0 or later. After you split a goal (the **refine** skill), ask a face that fits the branch a yes or no about the split. For an AND of X and Y under Z:

```bash
hwai maestro:decide --face @owner~alias --causal-state <fs_...> --keys "<Z>" \
  --question 'If "<X>" and "<Y>" were both true, would "<Z>" necessarily be true?'
```

Each answer is written to the state's log. Go on only at p 0.9 or above; a pass lets you go on and does not show the split is sufficient. Below 0.9, ask a second face. If the two disagree, or both are unsure, treat it as a gap: add the missing condition or a test. "Is X needed?" checks for padding. It is a smell test, never evidence.

**Ranking routes.** Under an OR, ask which candidate settles the goal on its own and is most likely to work. A ranking says what to try first. It never rules a route out.

## Reading the answer

- A probability is how likely the answer is right, as this face judges it. For a yes or no, 0.7 and 0.3 are fair starting thresholds; give the band between them its own outcome.
- No clear winner (top under 0.6, or a lead under 0.2) usually means the choice belongs to an authority. Ask, and record the answer with `--said`.
- A different face can rank the same options differently. Say which face ranked them.
- Rank a pool under a face that proposed none of it, so no view grades its own ideas.
- After ranking, test the top candidate. Record the run with `hwai state:edit "<test>" --status verified --tested "<candidate>" --evidence "<what the run showed>"`. A rank is never evidence.

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai maestro:decide --help` lists `--causal-state`.

- `hwai maestro:decide --face @owner~alias --causal-state fs_... --keys "<a>,<b>" --question "<which one?>" --option ...` sends parts of a causal state beside `--state`. **Always pass a part flag** (`--graph`, `--log`, `--query`, `--keys`, `--synopsis`): the id alone is refused.
- The decision is written into that causal state's log with a `dec_` id and the `why_` id of its answer. Reference it from the premise it settled: `hwai state:edit "<key>" --context dec_...`.
- When a premise a decision rested on changes, the decision is reopened and listed in the write's `reopened`. Decide it again before relying on it.

**Next:** **state** to record the test on the top candidate; **check** before you report.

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
