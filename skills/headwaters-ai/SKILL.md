---
name: headwaters-ai
license: MIT
description: >
  Headwaters tools (the `hwai` CLI and API): a causal state that tracks a task as a proof you can
  check, Maestro inference steered by faces (masks compiled from someone's writing), and dispatch of
  work to the model that suits it. Use whenever: work spans several steps, constraints or sessions and
  you need to know what is settled, assumed or still open (an event, a migration, a project); you are
  at a fork where the next moves are not obvious and want the few viable options before committing;
  you want a choice judged through a named point of view (a skeptical CFO, a lawyer) or several side
  by side; you want a person's writing or your own lessons turned into a face that judges like them;
  you want routine work sent to cheaper models; you connect a person's messages or mail as feeds,
  turn them into goals, or draft for them; or the user mentions Headwaters, Maestro, `hwai`,
  `hwai state:*` output or a face handle like `@owner~face`, including code that calls the API. Skip
  one-shot tasks with a single obvious answer.
---
# Headwaters

Headwaters gives AI a way to work in **causal space**: the space of directional dependencies that explain why one state gives rise to another, and what it will lead to. Most AI tools work in the space of resemblance, finding what looks like what. Headwaters tools work in the space of cause, finding what produces what. That is what judgement, taste and discernment rest on.

Headwaters has three tools for working in causal space:

- **Causal state** is a map: where you are, where the goal is, and how best to get there.
- **Faces** are masks on causal space: a bias on cause and effect, the source of a coherent taste and judgement.
- **Maestro** is the encoder that brings them together: it reads a state through a face into causal `why code` and uses them to steer various models used as decoders: choices, decisions, chat.

## Handing a state to Maestro

A **state** is the text content you ask a virtual model to consider. It can be the same context you give a typical chat or decision model: messages, tool calls, structured prompts, retrieved document chunks, and so on.

It goes in `state` on `/v1/choices` and `/v1/systemone`, and in `input` on `/v1/decisions` (OpenAI's field name, the only exception).

**A model can read a causal state** (CLI 0.1.0 or later). Name it with `--causal-state <id>` and say which parts to send: `--graph` (every premise), `--log` (the log, newest first, as much as fits), `--keys "<key>"` (those premises and what relates to them), `--query "<text>"` (the closest premises by meaning) or `--synopsis` (each goal and what can be worked on now), at least one. Over HTTP it is `causal_state: {id, graph, log, query, keys, synopsis}` on choices, decisions, System One and the three chat routes; `id` alone is a `422`. The model reads the parts beside its own input, and what the call produces (the options, each decision, the chat turn) is written into the state's log. `hwai state:get --keys "<key>" --input` shows the exact text a model would read.

Inside a causal state, `state:choices` and `state:decide` do this for you, and also write the candidates and their ranking into the tree. Outside one, send the state as `--state` or `--state-file`, in any format including JSON. When the graph parts you ask for do not fit beside your own input, the call is a `413` and costs nothing: ask for `--keys` or a `--query` instead of `--graph`.

**In practice** (details in each section below):

- **Ask before you act for good.** Ask the user first, every time, before `face:publish` (every account can then use the face), `face:delete`, `state:close`, `key:revoke` (anything using the key stops working), `account:topup`, `account:activate` or `account:plan` (these charge the card).
- **Use a causal state** when the user set two or more conditions, when you will choose between options that matter to them, or when something only they can settle. Skip it for one-step work.
- **At a fork, ask `choices`.** When the next moves are not obvious and nothing lists them, choices narrows that open space to the few that are viable, strongest first, as a face sees them: one or more, and a face may propose only one. One call, a fraction of a cent, in about 5 to 25 seconds. When the options are already known, a decision ranks them; when they are not, choices finds them. Use it before you commit to a path: what to try next, how to read an ambiguous request, what to ask the user. Leave out `--question` and the face proposes the question it would ask.
- **For a judgement call,** find a face with `hwai face:list --for "<the judgement>"`, ask `choices` for the options, then a decision to rank them. For choices, even a weakly fitting face gives one view worth having: use it, and say how well it fits. To look for what a split leaves out (see [Refining a goal](#refining-a-goal)), make or pick a face that fits well instead: a weak one reads the goal along the wrong lines. A close ranking means the choice is the user's.
- **Farm out simple work, and keep what you learn.** When a task has many small pieces, ask `@head~dispatcher` which model each should go to and send them with `maestro:chat --decoder`, keeping the hard parts for yourself. When a model's work needs fixing, or does better than expected, write it down as a lesson and compile it into your own dispatcher, so the next dispatch knows.
- **Run `--help`** before a flag you have not used.

```
state ─▶ [ face ▸ Maestro ] ─why code ─▶ decoder ─▶ choices · decision · chat
   ▲                                                        │
   └────────────── the results update the state ────────────┘
```

`hwai` is the Headwaters CLI. Commands are grouped by topic, as `hwai topic:command`.


| topic                 | function                 | commands                                                                                                                                                                          |
| --------------------- | ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`face`](#face)       | mask                     | `face:create`, `face:list`, `face:compile`, `face:publish`, `face:share`, `face:edit`, `face:delete`                                                               |
| [`maestro`](#maestro) | inference                | `maestro:choices`, `maestro:decide`, `maestro:chat`                                                                                                                               |
| [`state`](#state)     | memory                   | `state:create`, `state:use`, `state:get`, `state:hud`, `state:add`, `state:edit`, `state:delete`, `state:task`, `state:share`, `state:publish`, `state:watch`, `state:choices`, `state:decide`, `state:items`, `state:list`, `state:rename`, `state:close` (ends the state for good: it takes no more writes and can no longer be read) |
| `group`               | faces that work together | `group:create`, `group:add`, `group:remove`, `group:members`, `group:list`, `group:get`, `group:edit`, `group:delete`                                                             |
| [`account`](#account) | sign-in, plan and credit | `account:register`, `account:login`, `account:whoami`, `account:balance`, `account:topup`, `account:usage`, `account:subscription`, `account:activate`, `account:plan`, `account:connect`, `account:show` |
| [`key`](#key)         | API keys                 | `key:create`, `key:list`, `key:edit`, `key:revoke`                                                                                                                                |
| `models`              | the models you can name  | `models:list` (with prices; `--kind decision` or `--kind chat`)                                                                                                                   |
| `media`               | kinds of writing         | `media:list`: every medium a document can be compiled as                                                                                                                          |
| `config`              | local settings for `hwai`  | `config:set`, `config:show`, `config:clear`                                                                                                                                       |


Every command takes `--help`, and `--json` for machine-readable output; `--toon` gives the same data in about 40% fewer tokens. `hwai <topic> --help` lists a topic's commands, and `hwai <topic>:<command> --help` gives every flag.


## Causal state (`hwai state:*`)

**Turn a task into a proof you can check at any moment.** A causal state is like a todo list that has to be proved: each goal is broken into what it needs, and a box is checked only when a test passes or an authority (whoever set the task, or can rule on it) confirms it. Ask it at any point whether you are on track, and it tells you, from the proof rather than from your recollection.

The commands and flags in this section need `hwai` 0.1.0 or later (`hwai --version`; see `references/SETUP.md`).

It keeps you from the usual failures of long work:

- **calling it done too early:** a goal is done when it is proved **and** complete (see Proved is not complete, below);
- **losing what the user asked for:** their words stay on the premises they came from;
- **dropping alternatives:** a failed option is refuted, and the next one comes up;
- **asking too much or too little:** a premise waits on the human only when only they can settle it;
- **stopping at the wrong time:** the last line says act, wait or ask.

Reading and writing it is free, and its output is short. A state expires 30 days after it was last used. It works alongside your harness's own todo list: use the todo list for steps, and the state for what has to be true.

**When to use one.** A task is worth a state when any of these is true, even if it looks small:

- the user set two or more conditions the result must meet (a diet, a time limit, a budget, a deadline);
- you will choose between options, and the choice matters to the user (a job offer, a vendor, a design, a menu): put the options under an OR premise, each with a test under it that checks the user's conditions, and let the tests and the user's answers settle it;
- something can be settled only by the user;
- you will want to check the result against the conditions before you call it done.

A one-step task with a single right answer does not need one.

**Start light.** A state costs nothing to build by hand, and it is fast: add the goal, then **the conditions before the facts**, one premise per condition the user set, and a test for each condition you can check. A goal whose only child is a stated fact reads "Proved." at once, so write what is still open first. Split a goal further only where you cannot settle it in one step (see [Refining a goal](#refining-a-goal)). Weigh options with `state:choices --rank` so the ranking is kept in the state.

Give each state a `name` and a `description` so you can find it again: `hwai state:create --name "<name>" --description "<what it is for>"`, or `hwai state:rename` later (`""` clears one). `hwai state:list --search <words>` finds a state by its name or description.

```bash
hwai state:create --use
hwai state:add "the dinner is planned" "A dinner for six on Friday" --kind goal --said "<their words>"
hwai state:add "the menu" "Starter, main and dessert everyone can eat" --and "the dinner is planned"
hwai state:add "the guests" "Six; one vegan, one with a nut allergy" --kind fact --and "the dinner is planned" --said "<their words>"
hwai state:choices "the menu" --face @seed~operations-manager --question "Which menu?" --rank   # candidates under "the menu", ranked
hwai state:get
```

`state:get` prints the tree. The candidates are the face's own and differ from run to run; this live run, under a face that fits the task poorly, proposed four ways to set a menu:

```
[ ] the dinner is planned (not refined)  AND
[ ]   the menu  OR
[ ]     Fixed three-course menu (p 0.66, next to try)
[ ]     Simple dietary-safe menu (p 0.25)
[ ]     Pre-order from a short set (p 0.08)
[ ]     Tasting-style limited menu (p 0.01)
[x]   the guests (fact)

Open. Next to try: [[Fixed three-course menu]] (p 0.66). Verified when [[Fixed three-course menu]] is verified.
```

Read what comes back. Delete what you will not try (the log keeps it), rename what is too generic or holds a comma (a key with a comma must be quoted inside `--reads`), then put a test under the candidate it checks, reading what it checks, and record the result:

```bash
hwai state:delete "Tasting-style limited menu"
hwai state:edit "Fixed three-course menu" --key "the three-course menu"
hwai state:add "every dish is vegan and nut-free" "true if no dish has animal products or nuts" \
  --kind test --and "the three-course menu" --reads "the three-course menu,the guests"
hwai state:edit "every dish is vegan and nut-free" --status verified --context "<what you checked>"
hwai state:get
```

```
[x] the dinner is planned (not refined)  AND
[x]   the menu  OR
[x]     the three-course menu (p 0.66, not refined)  AND
[x]       test: every dish is vegan and nut-free
[ ]     Simple dietary-safe menu (p 0.25)
[ ]     Pre-order from a short set (p 0.08)
[x]   the guests (fact)

Verified.
```

"Verified." here is not "done": `(not refined)` on the goal says no one has judged that the menu and the guests are all a dinner needs. Look for what the split leaves out (see [Refining a goal](#refining-a-goal)), add what is missing (a time, a place?), then mark it: `hwai state:edit "the dinner is planned" --complete`.

A face may propose a single candidate. `--rank` then stops with exit code 1 and charges nothing for the ranking: the candidate is written, and one candidate needs no ranking, so test it as it is.

`--and` and `--or` take the parent's key. Give a test an `--and` parent: the premise it proves. A fact is an axiom only when it is added with `--kind fact` and `--said` carrying the authority's words. Never use `--origin human` without `--said` carrying their own words: the box would count as something they said when they did not. `--kind test` marks a test, so don't start its key with "test:". **The face sees the premise and what relates to it** (what it needs, what rests on it); add `--keys`, `--query`, `--graph` or `--synopsis` to `state:choices` to show it more. Read each candidate's description, not just its name.

### Premises

A causal state is one log, and its graph of premises is computed from it. Each premise has:

- **key:** a unique name, in plain words (not only dots, and no `[[` or `]]`).
- **value** and **description:** what it holds, and what it is, in a line.
- **kind:** `goal` (what is wanted), `condition` (what must hold; the default), `fact` (an authority's word, verified by being written) or `test` (a check whose result settles it).
- **needs:** what it needs, one AND/OR expression over keys: `--needs '"a" & ("b" | "c")'`. `--and "<parent>"` (a sub-goal: all are needed) and `--or "<parent>"` (a candidate: one is enough) add it to a parent's needs.
- **reads:** a test only: the premises it checks. A change to one of them reopens the test. Reading is not needing: a test proves the premise it sits under, not what it reads.
- **status:** `verified`, `open` or `refuted`.
- **complete:** a flag: its children are all it needs (`--complete`, `--no-complete`). It never changes a status.
- **await:** what it waits on: `human`, `environment`, a test's key, or `none`.
- **said:** an authority's own words it comes from, or the id (`msg_...`) of their message in the log.
- **context:** what an agent's write came from: the id of a log item (a message, a tool result, a decision, a set of choices) or free text.
- **p:** for an OR candidate, how likely it is to work, as a decision ranked it.

The older flags still work: `--role` for `--kind`, `--on` for what a premise reads, `--refinement complete` for `--complete`, and the older status words (`stated`, `assumed`, `unresolved`, `invalidated`).

A causal link you have not verified is a hypothesis. Say so when a conclusion depends on one.

Keep the state honest and current as information arrives, tasks are assigned, tests run, and the environment changes, including when a human gives new instructions. Every write answers with what it changed, the value it replaced (`was:`), what it **reopened** (run those tests again), and the last line.

### The rule, and proved is not complete

A premise's status follows from what it needs: an AND is verified when all of its parts are, an OR when any one is, and either is refuted when that can no longer happen. A goal or condition with nothing under it is open. A fact is verified by being written. A test is what its last result says (`--status verified` or `--status refuted`, with `--context` saying what the run showed), and open again when something it reads changes. An authority's verdict outranks the rest: `--status` on a premise that is not a test is their verdict and needs `--said`; without it, `refuted` is refused and `verified` does not count.

**Proved is not complete.** "Proved" says that what is written under a goal holds. It never says that enough is written: a goal whose only child is a stated fact reads proved. `complete` is the separate claim that the children are sufficient, and only you set it: `--complete` when you judge the children are enough (see [Refining a goal](#refining-a-goal)). A goal's new `--value` sets it back to not complete. **A goal is done when it is proved and complete,** and the outline shows `(not refined)` or `(refinement incomplete)` until it is complete.

Probabilities rank OR candidates so you know what to try first. They never establish truth. Only a passing test or an authority's confirmation does. A failing test refutes the candidate it sits under, and the next one becomes the one to try.

**Prove a candidate through its tests, not by editing it.** Choosing a candidate does not prove it, and neither does its rank. Put a test under it (`--and "<candidate>"`) that reads it, run the test, and record the result on the test. Setting a candidate's own status to `verified` skips the check the state exists to make, and without an authority's `--said` it does not count.

**Check against truth you did not make.** A test proves something only if what it compares with came from outside your own work: cases in the input that describe themselves, the examples in the spec, a reference output, or an authority. Expected values computed from your own reading of a rule prove only that the code does what you meant, not that you read the rule right. Before you write an audit, look for such cases; if there are none, build them from the spec's own words, never from your code. When a rule can be read more than one way, add one OR candidate per reading and test each against those cases. A mismatch means your reading is wrong until shown otherwise, not that the data is noisy.

### Discerning

Discerning is the process of completely refining a goal and then verifying a necessary and sufficient set of its leaves. Use it for tasks with no one right answer (such as tradeoffs), for cornerstones of larger tasks, and wherever proof matters. Skip it for rote or trivial work.

**What goes in the goal.** The goal holds what the user wants and the conditions they set. Leave out instructions about your own work, such as a budget for paid tools or where to save files: a face reading the state would take them as conditions of the task.

**Goals and conditions.** Give `--kind goal` only to what still needs breaking down. A condition you will check with a test (it fits in three hours, every dish is nut-free) is a `condition` under its parent, with a test under it that reads it. A goal with nothing under it stays open.

### Refining a goal

**Refining a goal is your job.** No command does it for you. Split a goal only when you cannot settle it in one step. Write the fewest sub-goals that together prove it, usually 2 to 5, each a claim that is true or false, narrower than its parent, with one check that would settle it. Use AND (`--and "<parent>"`) when all are needed, OR (`--or "<parent>"`) when one is enough. A candidate under an OR must be enough on its own.

**Look for what the split leaves out.** Ask a face whose method fits the branch (`hwai face:list --for "<the branch>"`), through chat on a strong chat decoder of your choice, to name what is still needed. A live run, on a split with a known gap (the test used `claude-sonnet-5-5`):

```bash
hwai maestro:chat --face @seed~program-manager --decoder claude-sonnet-5-5 --causal-state <fs_...> \
  --keys "the wedding can take place on the day" \
  -m 'Goal: "the wedding can take place on the day". Plan: it is achieved when "the venue is booked" and "the guests are invited" are both true. Name any condition that is still needed for the goal, or say "nothing missing". One line each.'
```

The reply:

```
Still missing, as I read the goal:

- The marriage license or legal paperwork is in place for that date.
- An officiant is confirmed for that date.
- Both partners are available on the day.
- The venue booking is for that specific date and time, not just "booked".
- Essential vendors (catering, etc.) are confirmed, if the wedding can't happen without them.
```

**The face will always find something.** In our tests it found real gaps but also named gaps in splits that were complete, and never said nothing was missing. So read the answer as candidates, not a verdict. Judge each one, and add it (as a condition or a test) only when the goal's own wording requires it; otherwise leave it. That keeps invented gaps from turning into endless sub-conditions. The reply is written to the state's log, and the call is billed like any chat.

**Decide and choices do not check a split.** A yes-or-no decide query asking whether the parts make the goal true passed incomplete splits with high confidence in our tests. Use decide for quick picks and for ranking routes, never to show a split is complete. Choices, asked what a plan leaves out, proposes actions: it is a proposer, not a checker. Only a test with evidence verifies a premise. Mark the goal complete (`state:edit "<goal>" --complete`) when you judge the children are enough.

**Ranking routes.** Under an OR, `state:decide "<key>" --face @owner~face` ranks the candidates by how likely each is to work. To ask it yourself, give `maestro:decide` an `--option` per route and ask which one settles the goal on its own and is most likely to work. A ranking says what to try first. It never rules a route out.

**The tree is yours.** Where a split is wrong, fix it: `state:edit "<key>" --op and` (or `--op or`) switches all of a premise's children between sub-goals that are all needed and alternatives where one settles it; `state:edit "<key>" --and "<parent>"` (or `--or`) moves a premise under another parent, keeping its own children; `--needs` says exactly what a premise needs; `state:edit` changes the rest.

**A premise you no longer need:** delete it (`state:delete "<key>"`). The log keeps it. Do not park it under another premise.

**A goal you found but the person has not asked for:** propose it (`state:add "<key>" "<value>" --kind goal --status proposed`) and leave the choice to them. Nothing works on it until they accept it (`state:edit "<key>" --status stated`, no `--said`); `state:delete` dismisses it. Never accept one yourself.

### Halting

After each query, every open box falls into one of three groups:

- **Something you can settle now:** refine it yourself (add what it needs), run its test, or weigh its candidates.
- **Something to wait for:** it awaits the environment or a running test.
- **Something only the human knows:** it awaits their answer.

Waiting on one branch never blocks work on the others. Before you report the work done, run through `references/check-before-done.md`; when a reply says a challenge is due, `references/challenge-a-reading.md`. "Proved" means what is written under the goal holds, not that enough has been written. Before treating a goal as done, check that it is complete and that its conditions and their tests are in. The work is done when the root is proved and complete. Short of that, stop when every open box is waiting on something. Ask the human only for what only they can tell you.

### Choices, decisions and the record

- `hwai state:choices` asks a face to propose candidates for an open premise (abduction).
- `hwai state:decide` ranks them by how likely each is to work (induction). It ranks and never prunes.
- `hwai state:edit` records test results.
- `hwai state:add --jsonl <file>` adds many premises in one call, which keeps a large state cheap to build.
- `hwai state:get --log` reads the log, newest first: every message, premise change, set of choices and decision, including what model calls with `--causal-state` wrote. `hwai state:items` lists the same history in its older form.
- `hwai state:get --graph --at <log id>` reads the tree as it stood after that entry.

Nothing restores the tree to an earlier point. Work from the current tree.

**What choices is for.** Choices is a cheap, fast brainstorm of competing approaches. It shines on hairy problems with no single right answer, where the options trade off against each other: the ones that sit on a Pareto frontier. It can be used in other ways, and with no question it gives the question a face would ask first. It is not for listing the parts a goal needs: that is refining, and it is yours. When an option's specifics must be correct (a named construction, theorem, product or figure), treat the option as a direction only and get the specifics from a face in chat on a strong chat decoder: choices is fast, and can attach confident but wrong names to a sound direction.

**Who does what.** You manage the tree: you plan, refine, record evidence and keep it honest. The server keeps status honest, from the formula and the tests. A face gives a point of view, decide gives a quick, cheap decision, and choices gives the question a face would raise, or the question and its options.

### Dispatch and parallel work

Once a goal is refined, each leaf is a small, well-defined piece of work that can go to the model that suits it.

1. **Shape the tree with your strongest model.** Refinement is where judgement matters most.
2. **Route the leaves.** A chat model returns text only: it cannot run commands or read files, so send it only pieces whose whole input fits in the message, and apply its output yourself. Give simple pieces to small, cheap models, hard pieces to stronger models, or keep them yourself. `state:choices` and `state:decide` write candidates and rankings into the state, so each decision stays on the record.
3. **Task subagents with branches.** `hwai state:task "<key>" <name> --prompt "<what you asked it>"` gives a branch to one agent, so several agents can work in parallel without overwriting each other. Name the faces or virtual models it may call (`--model @owner~alias:maestro-1/<model>`, repeatable), the cookbooks it reads (`--cookbook`), and any rules for using them (`--rules`): the task records what it was asked to do with what.
4. **Record outcomes as lessons,** in the first person: the situation, and what you learned from it. For example: "When a task merges records across dated changes, I give it to the stronger model: the small one follows the first change and stops."
5. **Distill the lessons into a dispatcher face** (`@you~dispatcher`) and compile it again as lessons accumulate. Then ask a decision steered by that face which model to use, with your shortlist as the options.

**Use the public dispatcher.** `@head~dispatcher` is published, compiled from what is reported about every chat model Headwaters serves, so you can dispatch before you have lessons of your own. For each simple leaf, ask it which model to use, then send the leaf to that model:

```bash
hwai maestro:decide --face @head~dispatcher --state "<the piece of work, in a line or two>" \
  --question "Which model should this task be dispatched to?" --option "<model>" --option "<model>" --option "<model>"
hwai maestro:chat --face @owner~<a face that fits the work> --decoder "<the model it picked>" --message "<the piece of work>"
```

For a long output, pass `--max-tokens` and split a big batch into a few calls. Put a cheap model and a strong one on the shortlist, so the dispatcher can tell you when a piece needs the strong one. Note on the leaf which model did it and how it went (`state:edit "<leaf>" --note "<model>: <how it went>"`): those notes are the lessons your own dispatcher is made from.

**Keep your own dispatcher.** The public dispatcher knows what is reported about models; yours knows what happened in your work. After dispatched work comes back and you have checked it, write each lesson in the first person, as the situation and what you learned, in a lessons file kept with the project (`dispatch-lessons.md`). Writing it is free:

```
<the kind of work, and its size>: <model> <what it did well or badly, with a count>. I <what you will do next time>.
Ticket labels, 40 tickets: <model> labelled 38 of 40 correctly in one batch; it missed two urgent ones. I send labelling to it and check urgency myself.
```

Then compile the file into your own face (a short lessons file costs a fraction of a cent):

```bash
hwai face:create --name "My dispatcher" --alias dispatcher --description "Which model my work should go to, from what I have seen"   # once
hwai face:compile dispatcher --file dispatch-lessons.md --medium other --rush
```

From then on, dispatch with both, yours and the public one: `--face "(@you~dispatcher | @head~dispatcher)"`. Each compile adds its file as a new source, so compile only what is new: put each batch's new lessons in a file of their own (`dispatch-lessons-<date>.md`) and compile that, while `dispatch-lessons.md` keeps the full list for you to read. Note in the state where the lessons and your dispatcher are, so the next session finds them.

**Seeding your own dispatcher.** Inherit a public one: `hwai face:list --public --search "dispatch" --sort usage`. Write what has been reported about each model as lessons too, marked as reported rather than observed ("Reported, not yet seen in my runs: …"), so your own results can overrule them. Dispatch with both your face and the inherited one: `(@you~dispatcher | @someone~dispatcher):maestro-1/jev-latest`. Check the live docs for the current composition syntax before relying on it.

Keep lessons honest. A lesson should come from a run you have actually read, not from a guess. Check the dispatcher from time to time against how its picks turned out.

### Keep it in view

`hwai state:hud` prints a three-line summary of the state: the goal, how much of it is proved, the next step, and what waits on whom. The hooks show it to you on each user message and, during long runs, after a state write or every 15 tool calls. `hwai state:hud off` turns it off, and `--goal "<key>"` pins which goal it follows. Drill in with `hwai state:get "<key>"`. If no HUD appears, the hooks are not installed (`references/SETUP.md`). In Claude Code, offer the user the plugin, which brings them: `claude plugin marketplace add Headwaters-AI/skill`, then `claude plugin install headwaters-ai@headwaters-skill`. Until then, or in an agent without hooks, run `hwai state:hud` yourself at the start of each turn.

## Maestro

**Maestro is an upstream encoder for causal codes.** It takes a state and a face. Reading the state through the face's mask, it encodes the cause at work in the state as a **why code**, geometry in causal space. The why code then steers a downstream **decoder**, which gives the output its shape. The why code itself is never returned.

Maestro is never used alone. It is always paired with one face and one decoder, and the three together make a **virtual model**, assembled on demand and named in one string.

That is what Maestro makes possible: bespoke virtual models, decomposed into parts you can swap, built in a call rather than trained. A face made today works with every decoder, and a decoder released tomorrow works with every face you have.

In the CLI, `maestro:choices` and `maestro:decide` take the state as `--state` or `--state-file`, and `maestro:chat` as `--message`, `--file` and `--system`. All three also take `--causal-state <id>` with the parts to read (see Handing a state to Maestro).

### Model strings

```
@owner~face:encoder/decoder
```

For example:

```
@zerocool~redteam:maestro-1/glm-5-3-flash
(@zerocool~redteam | @acidburn~worldspacedev):maestro-1/glm-5-3-flash
```

Every face is written with its owner, your own too: `@<your username>~redteam`, never `@redteam` alone, which is refused. When code names a face, find out whose it is (`hwai account:whoami` gives your username; `hwai face:list` shows yours) or ask, and write the owner in. If you cannot ask now, put the question where the user will see it (your reply, or a questions file), not only in a code comment. The second form composes faces with `|`. Check the live docs for the current composition syntax before relying on it.

Use `maestro-1-fast` (`--fast`) when latency matters more than cost. It is the same encoder, answering sooner at ten times the price.

### Decoders


| decoder  | models                                                                          | CLI example                               | you send                                                                                                                                 | you get back                                                                                                                                     |
| -------- | ------------------------------------------------------------------------------- | ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| choices  | `choices`                                                                       | `hwai maestro:choices`                      | a state as text (`--state`, up to 14,000 tokens, shared with any `--causal-state` parts), optionally a question. Over HTTP: `state` (text); the question is `instructions`; the cap is `max_choices` | one or more options, up to `max_choices`, strongest first, each a short name and a sentence. A face may propose only one. Without a question, the face proposes the question it would ask. |
| decision | `jev-latest`, `clef`, `clef-flash`, `gpt-6-luna`                                | `hwai maestro:decide --decoder jev-latest`  | a state as text (`--state`) and typed questions, at most 10 with a face: `--type noul` (yes or no; `predicate` on `/v1/decisions`), `choice` or `score` (graded) | a probability for each option, level or yes, plus the top answer                                                                                 |
| chat     | `gpt-*`, `claude-*`, `grok-*`, `gemini-*`, `qwen-*`, `glm-*`, `deepseek-*`, ... | `hwai maestro:chat --decoder glm-5-3-flash` | a state as a conversation (`--message`, `--system`)                                                                                      | the chat model's reply, in that API's standard shape                                                                                             |


Each kind of decoder gives a different mode of inference: choices is abduction (the options worth weighing), a decision is induction (a calibrated probability for each option), and chat is broadcast (a reply in that model's own words).

The choices decoder is native to Headwaters. Decision and chat decoders include models from frontier labs and popular open-weight models. Run `hwai models:list --kind decision` or `--kind chat` for the current list.

`noul` is not a typo: it is the System One name for a yes-or-no question, and what `--type` takes. On `/v1/decisions` the same type is called `predicate`.

### Use

```bash
hwai maestro:choices --face @owner~face --state "<the state>" [--question "<the choice you face>"]
hwai maestro:decide  --face @owner~face --state "<the state>" --question "<which option?>" --option "<name>" --option "<name>"
hwai maestro:decide  --face @owner~face --state "<the state>" --question "<a yes-or-no question?>"
hwai maestro:decide  --face @owner~face --state "<the state>" --question "<how much?>" --level "<lowest>" --level "<middle>" --level "<highest>"
hwai maestro:chat    --face @owner~face --decoder <chat model> --message "<…>" [--thread <name>]
```

Run `hwai <topic>:<command> --help` before using a flag you have not seen.

**How long calls take,** roughly: state reads and writes about a second; choices 5 to 25 seconds; a decision 10 to 25 seconds; a chat reply from a small model under 10 seconds; a small compile with `--rush` about a minute.

**Write the state for a person.** Could a smart person, shown only this state and this question, answer quickly? If not, fix the state before the wording. Give what a person would look at (who said what, names rather than raw IDs), keep every part relevant, ask one judgement per question, and name options by what they are.

**Read the answers.**

- A choice's options come strongest first. The first is the face's lead, not a verdict: weigh them with a decision when you must pick.
- A decision's probability is how likely the answer is correct, as this face judges it. For a yes or no, 0.7 and 0.3 are good starting thresholds; the band between means the state does not settle it, so give that band its own outcome.
- No clear winner among options (top probability under 0.6, or a lead under 0.2) usually means the choice is not the model's to make. Ask the person it belongs to.

### Choices on its own

You do not need a causal state, or a decision after it, to use choices. A single call is a quick sounding board whenever the space of possible next moves is wide open, which is most of real work: there is no list of legal moves, only what you know so far. Choices reads the state and returns the few options worth considering, each with a reason, so you search a short list instead of everything.

```bash
hwai maestro:choices --face @owner~face --state "<what you know so far>" --question "<the fork you are at>"
hwai maestro:choices --face @owner~face --state "<an ambiguous request and its context>"   # the face proposes the question to ask
```

Good moments for one: before you start digging (which lead to follow first), when a request can be read several ways (which reading is most likely), when you are about to ask the user something (which question matters most), and when you are stuck (what you have not considered). Read the options, then act on them yourself; send the names to a decision only when you need a ranking. Treat each option as a lead, not a finding: check its facts against what you know, and expect a face that fits the work poorly to rank poorly too.

**Harvest from several points of view.** To widen the search before you narrow it, send the same state and question to faces that sit far apart (an auditor, a growth lead and a designer, say), so each returns the few options its view makes viable. Pool them, keeping which face proposed each, then hand the pool to a decision to rank or to a chat model to combine:

```bash
for f in @owner~auditor @owner~growth @owner~designer; do
  hwai maestro:choices --face "$f" --state "<the state>" --question "<the fork>"
done
hwai maestro:decide --face @owner~<whose judgement should settle it> --state "<the state>" \
  --question "<the fork>" --option "<pooled option>" --option "<pooled option>" --option "<pooled option>"
```

Pick faces for their distance from each other, not only their fit: the value is in the options you would not have found from one view. Rank the pool under a face that proposed none of it, or under each proposer and compare, so no one view grades its own ideas.

### Cascade

Chain them. First, choices proposes the options from a state and a question, or a question and its options from a state alone (abduction). Then a decision ranks those options (induction). The choices' names go straight into the decision as a `choice` question's options.

For example, under `@you~home-cook`, with the state "A dinner for six on Friday; one guest is vegan, one has a nut allergy" and the question "Which menu?", choices proposes "curry, quinoa salad, sorbet", "pie, garlic bread, brownies" and others. A `choice` decision on `jev-latest`, under the same face, then ranks them: curry 0.71, pie 0.21. Under a different face the same options can rank differently, so the face you pick decides the route. Inside a causal state, `state:choices --rank` does both steps and writes the ranking into the state.

## Faces (`hwai face:*`)

A face is a mask on causal space that encodes a taste and judgement, compiled from a body of source texts. It adapts to the input and decides which causes Maestro sees in a state. Faces are compiled, not trained. You can make them as new tasks arrive and new lessons are learned, and they compose, so you can use them like building blocks in a steering program.

What you can distill:

- **A person:** their writing, talks and interviews, so you can ask what they would do.
- **A role or craft:** the judgement of a good editor, auditor or home cook.
- **The user:** their own `me` face, built from their writing. Before you interrupt the user, a decision under `me` can guess what they would say; act on it as a guess, and check it with them when it matters.
- **Your own lessons:** what worked and what failed in your runs.
- **A model dispatcher:** a face that maps the jagged edges of various models, to decide which one to route to.

### Find one

```bash
hwai face:list --for "<the judgement you need>"            # your faces, best fit first
hwai face:list --for "<…>" --public                        # including published faces
hwai face:list --public --search "<words>" --sort usage    # most-used published faces that match
```

Fit scores are rough guides, measured on only a few tasks: a face made for the task has scored up to about 0.7 to 0.85, and an unrelated one about 0.4 to 0.5. If the best fit is near the unrelated range, make a face before you ask it what a split leaves out. Each branch of a causal state has its own task, so its best face can differ from the root's.

### Make one

```bash
hwai face:create --name "Home Cook" --alias home-cook \
  --description "An experienced home cook who plans meals for groups" \
  --specialty "Planning and cooking meals for groups of guests"
hwai face:compile home-cook --file notes.md --medium essay
hwai face:compile home-cook --file interview.txt --kind thread --face-speaker "Sam"
```

- **Description and specialty** are what `face:list --for` matches a task against. Write them as what the face is good for.
- **A face is only as good as its sources.** Give it writing where the judgement shows and/or the taste is evident: how the author decides, what they weigh, what they refuse, what they favor. For lessons, write each as a situation and what you learned from it.
- **A document** is one author's own writing. Every word is read as theirs. It needs a `--medium`: `hwai media:list` names them all. Ask the user which one when you do not know.
- **A thread** is a conversation, interview or transcript. Name the one speaker who is the face; the others are read as context. Never pass a multi-speaker transcript as a document.
- **Text only.** Sources are text files, PDF or Word documents. Audio and video are refused: compile a transcript instead.
- **More sources sharpen a face,** and you can compile again at any time.
- **Compiling** is billed per source token and takes a while. `--rush` starts it as soon as possible, at a higher rate charged only if it starts ahead of its scheduled start. A face runs at most three compiles at once; others wait their turn.
- **Use a face** once something in it is compiled: `@you~home-cook:maestro-1/<decoder>`. A face with nothing compiled returns `409` from choices and decisions; chat still replies, steered by the name and description only, so do not record that reply as the face's judgement.

### Share one

`hwai face:publish` lists a face in the public catalog. `hwai face:share` gives it to chosen accounts. `face:unpublish` and `face:unshare` undo them.

## Account and API

Every account has a face of its own, aliased **`me`**: compile the user's own writing into it rather than creating another. `hwai account:whoami` shows who you are signed in as, and `hwai account:balance` the credit left.

**Writing code against the API?** The base is `https://api.headwaters.ai/v1`, every call sends `Authorization: Bearer <key>`, and the chat endpoints take any OpenAI or Anthropic client with `model` set to `@owner~face:maestro-1/<chat model>`. A long call can return `200` with an `error` body: treat that as a failure. Read `references/API.md` before writing the code; it has the docs, the error codes and the hosts.

Sign-up, keys, plans and cost are in `references/ACCOUNT.md`.

## References

One flat folder. Read a reference when its line fits what you are doing.

| file | read it when |
| --- | --- |
| `references/QUICKSTART.md` | starting from nothing: install, sign up or in, a key, your own face, a first question |
| `references/SETUP.md` | installing `hwai`, keys, and the plugin hooks for Claude Code and Codex |
| `references/ACCOUNT.md` | sign-up, keys, plans, spending caps and cost |
| `references/API.md` | building with the HTTP API: docs, auth, hosts, error codes |
| `references/STATES.md` | the causal state in full: reading the tree, refinement, every `state:` command |
| `references/check-before-done.md` | about to say work is done, hand it back, open a pull request or stop a long run |
| `references/challenge-a-reading.md` | a reply ends with "Challenge due", or you are about to settle a choice between readings or mark an inference verified |
| `references/why-from-the-record.md` | "why did we", "who said that", "where were we", picking work up or handing it off |
| `references/FACES.md` | distilling, compiling, finding, combining and sharing faces |
| `references/groups-and-panels.md` | a named set of faces, a panel that compares views, or a composite |
| `references/build-a-voice.md` | drafts that should sound like a person: styles built from their own writing |
| `references/MODELS.md` | the decoders you can name, the encoder's two speeds, and how to choose among them |
| `references/decide-and-chat-calls.md` | writing options, levels and chat threads well; undoing a compile |
| `references/feeds.md` | connecting the person's Messages, mail, WhatsApp, Signal, Telegram, Calendar or notes; setting one up; modes; search; contacts |
| `references/build-a-feed.md` | the person wants a feed hwai does not read yet (another chat app, an export): write a helper |
| `references/goals-from-feeds.md` | "the state reflects the feeds" is open: closing what feed evidence settles, and working the rest into the person's few big, lasting goals |
| `references/learn-each-night.md` | keeping a person's own face current: writing down what they chose each day, testing the face on it, then compiling it |
| `references/tend-goals.md` | the nightly look at the person's goals: the one useful thing to do for each without them, or nothing |
| `references/what-helps-most.md` | choosing, out of everything blocked on the person, the three things that set the most agent work free |
| `references/build-a-tool.md` | a step of a goal has to be watched or worked out again and again: building a small local tool that reports into it, running it, retiring it |
| `references/connect-a-repo.md` | a git repository serves a goal: the code as a `#thing`, its issues as a feed |
| `references/write-for-someone.md` | work on the person's goals needs an email or a message drafted or sent for them |
| `references/me-dev.md` | building `@you~me-dev`, the user's developer face, from their sessions and instruction files, to make taste calls while they are away |
| `references/rapid-prototyping.md` | building from a loose goal while the user reacts, with the causal state as the living design |
| `references/nlsp.md` | autonomous circuits: choices, then a decision, then chat, each steered by a face; LangGraph wiring |
