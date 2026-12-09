---
name: state
description: >
  Keep a task as a causal state: a graph of premises (goals, conditions, facts, tests) on the
  server that says at any moment what is verified, what is open and what to do next. Use when the
  work has two or more conditions the result must meet (a budget, a deadline, a diet, a spec), when
  you will choose between options and the choice matters, when something can be settled only by an
  authority, when work spans sessions or agents, or when `.headwaters/state` already exists in the
  directory. Covers `hwai state:create`, `add`, `edit`, `get`, `delete`, `claim`, `items`, `list`.
  Skip one-step tasks with a single right answer.
---
# Causal state

A causal state is a list of what has to be true, kept as a graph. Each node is a **premise**, named by its key. A box is checked only when a test passes or an authority says so. Ask it where you stand and it answers from the graph, not from what you recall.

**Reads:** `.headwaters/state` (which causal state this directory uses), `hwai state:get`.
**Writes:** premises and test results, with `hwai state:add` and `hwai state:edit`. All free.
**Works beside** your harness's todo list: the todo list holds steps, the causal state holds what must be true.

## Start light

By hand it takes a minute and costs nothing. Write the goal, then the conditions and their tests, then the facts.

```bash
hwai state:create --use --name "<a name>" --description "<what it is for>"
hwai state:add "<goal>" "<what must be true at the end>" --role goal --said "<an authority's words>"
hwai state:add "<condition>" "<one thing that must hold>" --and "<goal>"
hwai state:add "<test>" "true if <what a check would show>" --role test --and "<goal>" --on "<condition>"
hwai state:add "<fact>" "<what an authority stated>" --and "<goal>" --said "<an authority's words>"
hwai state:get
```

For example, an offsite with three conditions an authority set:

```bash
hwai state:add "the offsite is booked" "A two-day offsite for twelve in May" --role goal --said "<their words>"
hwai state:add "the budget" "At most 4,000 euros in all" --and "the offsite is booked" --said "<their words>"
hwai state:add "the venue" "A venue that takes twelve with one meeting room" --and "the offsite is booked"
hwai state:add "the venue fits the budget" "true if the venue's quote is at most 4,000 euros" --role test --and "the offsite is booked" --on "the venue,the budget"
```

- `--role goal` is for what still needs breaking down. `--role test` is a check that comes out true or false. No `--role` is a plain premise: a condition, or a fact.
- `--and "<parent>"`: the parent needs this and every other AND child. `--or "<parent>"`: this is one candidate for the parent, and one verified candidate settles it.
- `--on "<key>"`: what this premise reads. Give a test the premise it checks.
- `--said "<words>"`: an authority's own words, as given. A fact counts as stated by an authority only when it is added with `--said`. Never pass `--origin human` without `--said`: the box would read as an authority's word when it is not.
- One premise per condition. A long value is fine; a value that mixes two conditions is not.
- Give a test a parent, or it shows as a root of its own. Do not start a test's key with "test:".
- **Candidates you add by hand** with `--or`: once they are all in, mark the parent `hwai state:edit "<the OR premise>" --refinement complete`, or the last line goes on asking for the test to pass on every candidate. `state:choices` marks it for you.
- `hwai state:add --jsonl <file>` adds many in one call.
- Name it so it can be found again (`--name`, `--description` on create, or `hwai state:rename --name "<name>"`). A causal state expires 30 days after it was last used.

Read `hwai state:get` after every few writes. Its last line says whether the goal is proved, refuted or open, what to try next and what would prove it. Do not write that outline from memory; read it.

A causal link you have not verified is a hypothesis. Say so when a conclusion rests on one.

## Record what you find

```bash
hwai state:edit "<test>" --status verified --evidence "<what the run showed>"
hwai state:edit "<test>" --status invalidated --tested "<candidate>" --evidence "<what the run showed>"
hwai state:edit "<fact>" --value "<the new value>" --await none --said "<an authority's words>"
hwai state:edit "<key>" --note "<a remark>"
hwai state:edit "<goal>" --refinement complete      # you have checked that what is under it is enough
```

- Verify a candidate through a test that reads it, with `--tested "<candidate>"` on the run. Setting a candidate's own status to verified because it ranked first skips the check the graph exists to make.
- You cannot verify a condition by saying so. Write a test, run it, record the result. Only an authority's words (`--said`) settle a premise without a test.
- `--await human`, `--await environment` or `--await "<test key>"` says what a premise waits on. `--await none` clears it.
- The graph is yours to shape: `--op and|or` switches a premise's children, `--and`/`--or` on an edit moves a premise under another parent, `hwai state:delete "<key>"` removes one.

## What an authority says, in the graph

- **A task** is a goal with their words: `--role goal --said "<their words>"`. A condition they set (a budget, a deadline, a must) is a plain premise under it, with a test that reads it when it can be checked.
- **A fact they give** has no role, carries their words (`--said`), and sits under what needs it (`--and`) or is read by what uses it (`--on`).
- **Their answer to a premise that waits on them:** `hwai state:edit "<key>" --value "<the answer>" --await none --said "<their words>"`.
- **They change their mind:** edit the same premise with their new words; never add a second one beside it. A change to the task itself is a new value on its goal, and the goal's refinement falls back to incomplete.
- **They turn a candidate down:** `hwai state:edit "<candidate>" --status invalidated --said "<their words>"`.
- **An explanation or an aside** about a premise: `hwai state:edit "<key>" --said "<their words>"`. It changes nothing else.
- **A question about progress** is answered from `hwai state:get`; reading writes nothing.

## "Proved" is not "complete"

**Proved means what is written under the goal holds. It does not mean enough was written.** A goal with one fact under it can read proved. Before you act on "Proved":

1. every condition an authority set is a premise under the goal;
2. every condition you can check has a test, and the test has a recorded result;
3. the goal is marked complete (`--refinement complete`) by you, after checking 1 and 2 and the split (the **refine** skill's decide check).

A premise with children stays open until its refinement is complete, even when every child is proved. A goal with no children stays open however its tests turn out: give `--role goal` only to what still needs breaking down, and make a condition you will test a plain premise.

The **check** skill runs this before you report.

## Discerning

Discerning is refining a goal completely and then verifying a necessary and sufficient set of its leaves. Use it for work with no one right answer (a tradeoff), for the cornerstone of a larger task, and wherever proof matters. Skip it for rote or trivial work.

1. The goal holds what is wanted and the conditions an authority set, nothing about your own work (where files go, a budget for paid tools).
2. Break it down until every branch ends in a leaf: a test, or something only the environment, a running test or an authority can supply. Always by hand: where the conditions are not known, the **refine** skill says how to split a goal and check the split.
3. Every premise with children is marked complete by you, when you judge its children are enough; the decide check is one input.
4. Verify the leaves the goal needs, each by a test run on the real thing or an authority's word.

## Reading

```bash
hwai state:get                          # the whole graph, and the last line
hwai state:get "<key>"                  # that premise, its branch, and every message linked to it
hwai state:get "<key>" --up             # the path from its root down to it
hwai state:get --query "<words>"        # the premises closest to a text, by meaning
hwai state:get "<key>" --up --context   # the same selection written for a model: send it as --state
hwai state:items                        # the history: every write, decision and proposal, in order
hwai state:list --search "<words>"      # find a causal state by its name or description
hwai state:use fs_...                   # use an existing one in this directory
```

## Halting

After each reading, every open box is one of three things:

- **something you can settle now:** run its test, break it down, weigh its candidates;
- **something to wait for:** the environment, or a test that is running;
- **something only an authority knows:** it waits on their answer.

Waiting on one branch never blocks the others: go on with the rest. The work is done when the root is proved **and** complete (above). Short of that, stop only when every open box waits on something. Ask an authority only for what only they can tell you, and ask for all of it at once.

## Several agents

`hwai state:claim "<key>" <your name>` gives you that premise's branch for 30 minutes (`--ttl <seconds>`); a write into it by anyone else is refused. Pass the same name as `--as <your name>` on your writes. `hwai state:claim "<key>" --release` gives it back; `hwai state:claim --release --agent <name>` releases every claim that agent holds. A claim covers the premise and everything under it, never what it reads.

## Building while someone reacts

For a loose goal built fast while an authority reacts to what they see, read `references/rapid-prototyping.md`: every comment becomes a premise where it belongs, so nothing they say is lost.

## After the next deploy

> **Not live in CLI 0.0.10.** Use this section only when `hwai state:add --help` lists `--kind`. Until then the flags above are the ones that work. The older flags keep working after the deploy.

- A premise has a **kind**: `goal`, `condition` (the default), `fact` or `test` (`--kind`).
- Its one edge is **needs**: an AND/OR expression over keys, `--needs '"a" & ("b" | "c")'`. `--and` and `--or` still join a parent's needs.
- A test **reads** the premises it checks (`--reads "<a>,<b>"`). Reading never counts for truth; a change to a premise it reads reopens the test.
- Status is three words: `open`, `verified`, `refuted`. Truth follows `needs` alone: AND holds when every operand is verified, OR when any one is. An authority's verdict (`--status` with `--said`) outranks `needs`. Completeness never changes truth, which is why the "Proved is not complete" rule above matters more, not less.
- A test result is `--status verified|refuted` with `--context <id>` naming the log item that shows it, or `--note "<text>"`. `--complete` and `--no-complete` replace `--refinement`.
- A write answers with `was` (the earlier value) and `reopened` (every test, premise and decision that fell back to open). Run the reopened tests again.
- Reading takes parts: `hwai state:get --graph`, `--log`, `--keys "<a>,<b>"`, `--query "<text>"`, `--synopsis`, `--at <item id>`, and `--input` for the exact text a model would read.
- A causal state built before the deploy may read differently after it: read it again before you trust an old "Proved".

`references/AFTER-DEPLOY.md` has the full model.

**Next:** **refine** to split a goal yourself and check the split; **choices** for candidates under an OR premise; **decide** to rank them; **check** before you report; **why** to read the record.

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
