---
name: headwaters-ai
license: MIT
description: >
  Headwaters tools (the `hwai` CLI and API): a causal state that tracks a task as a proof you can check,
  Maestro inference steered by faces (masks compiled from someone's writing), and dispatch of work to
  the model that suits it. Use whenever: work spans several steps, constraints or sessions and you
  need to know what is settled, assumed or still open (planning an event, a migration, a project); you
  are at a fork where the next moves are not obvious and want the few viable options before
  committing; you want a choice judged through a named point of view (a skeptical CFO, a lawyer, a
  designer) or several side by side; you want a person's writing or your own hard-won lessons turned
  into a face that judges like them; you want routine pieces of work sent to cheaper models, and to
  remember which models did well; or the user mentions Headwaters, Maestro, `hwai`, `hwai state:*` output
  or a face handle like `@owner~face`, including code that calls the API. Skip one-shot tasks with a
  single obvious answer.
---
# Headwaters

Headwaters gives AI a way to work in **causal space**: the space of directional dependencies that explain why one state gives rise to another, and what it will lead to. Most AI tools work in the space of resemblance, finding what looks like what. Headwaters tools work in the space of cause, finding what produces what. That is what judgement, taste and discernment rest on.

Headwaters has three tools for working in causal space:

- **Causal state** is a map: where you are, where the goal is, and how best to get there.
- **Faces** are masks on causal space: a bias on cause and effect, the source of a coherent taste and judgement.
- **Maestro** is the encoder that brings them together: it reads a state through a face into causal `why code` and uses them to steer various models used as decoders: choices, decisions, chat.

## Handing a state to Maestro

A **state** is the text content you ask a virtual model to consider. It can be the same context you give a typical chat or decision model: messages, tool calls, structured prompts, retrieved document chunks, and so on.

It goes in `state` on `/v1/choices` and `/v1/systemone`, and in `input` on `/v1/decisions` (OpenAI's field name, the only exception). A virtual model never reads a causal state itself: send its text (`hwai state:get --context`, or `GET /v1/states/{id}/items?format=context`) as the state.

Inside a causal state, `state:choices` and `state:decide` read the state, send it, and write the options and decisions back into the tree for you. Outside one, hand Maestro the state yourself: query the state for what the call needs and send that, in any format including JSON (`maestro:choices` and `maestro:decide` take `--state` or `--state-file`). `hwai state:get --context` (or `GET /v1/states/{state_id}/items?format=context`) is the state written for a model, ready to send as `--state`; add a key, `--up` or `--depth` for one branch.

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
| [`state`](#state)     | memory                   | `state:create`, `state:use`, `state:get`, `state:hud`, `state:add`, `state:edit`, `state:delete`, `state:claim`, `state:choices`, `state:decide`, `state:items`, `state:list`, `state:rename`, `state:close` (ends the state for good: it takes no more writes and can no longer be read) |
| `group`               | faces that work together | `group:create`, `group:add`, `group:remove`, `group:members`, `group:list`, `group:get`, `group:edit`, `group:delete`                                                             |
| [`account`](#account) | sign-in, plan and credit | `account:register`, `account:login`, `account:whoami`, `account:balance`, `account:topup`, `account:usage`, `account:subscription`, `account:activate`, `account:plan`, `account:connect`, `account:show` |
| [`key`](#key)         | API keys                 | `key:create`, `key:list`, `key:edit`, `key:revoke`                                                                                                                                |
| `models`              | the models you can name  | `models:list` (with prices; `--kind decision` or `--kind chat`)                                                                                                                   |
| `media`               | kinds of writing         | `media:list`: every medium a document can be compiled as                                                                                                                          |
| `config`              | local settings for `hwai`  | `config:set`, `config:show`, `config:clear`                                                                                                                                       |


Every command takes `--help`, and `--json` for machine-readable output; `--toon` gives the same data in about 40% fewer tokens. `hwai <topic> --help` lists a topic's commands, and `hwai <topic>:<command> --help` gives every flag.


## Causal state (`hwai state:*`)

**Turn a task into a proof you can check at any moment.** A causal state is like a todo list that has to be proved: each goal is broken into what it depends on, and a box is checked only when a test passes or the human confirms it. Ask it at any point whether you are on track, and it tells you, from the proof rather than from your recollection.

It keeps you from the usual failures of long work:

- **calling it done too early:** the goal is proved only when everything under it is;
- **losing what the user asked for:** their words stay on the premises they came from;
- **dropping alternatives:** a failed option is refuted, and the next one comes up;
- **asking too much or too little:** a premise waits on the human only when only they can settle it;
- **stopping at the wrong time:** the last line says act, wait or ask.

Reading and writing it is free, and its output is short. A state expires 30 days after it was last used. It works alongside your harness's own todo list: use the todo list for steps, and the state for what has to be true.

**When to use one.** A task is worth a state when any of these is true, even if it looks small:

- the user set two or more conditions the result must meet (a diet, a time limit, a budget, a deadline);
- you will choose between options, and the choice matters to the user (a job offer, a vendor, a design, a menu): put the options under an OR premise, the user's conditions beside them, and let tests and the user's answers settle it. `state:choices` marks the OR premise refined for you; when you add the options by hand with `--or`, mark it yourself once they are all in, with `state:edit "<the OR premise>" --refinement complete`, or the state goes on asking for the test to pass on every option;
- something can be settled only by the user;
- you will want to check the result against the conditions before you call it done.

A one-step task with a single right answer does not need one.

**Start light.** A state costs nothing to build by hand, and it is fast: add the goal, one plain premise per condition the user set, and a test for each condition you can check. Refine (paid, and slower) only where you do not yet know what the goal depends on. Weigh options with `state:choices --rank` so the ranking is kept in the state.

Give each state a `name` and a `description` so you can find it again: `hwai state:create --name "<name>" --description "<what it is for>"`, or `hwai state:rename` later (`""` clears one). `hwai state:list --search <words>` finds a state by its name or description.

```bash
hwai state:create --use
hwai state:add "the dinner is planned" "Dinner for six on Friday" --role goal --said "<their words>"
hwai state:add "the guests" "Six; one vegan, one with a nut allergy" --and "the dinner is planned" --said "<their words>"
hwai state:add "the menu" "Starter, main and dessert everyone can eat" --and "the dinner is planned" --on "the guests"
hwai state:add "every dish is vegan and nut-free" "true if no dish has animal products or nuts" --role test --and "the dinner is planned" --on "the menu"
hwai state:choices "the menu" --face @owner~home-cook --question "Which menu?" --rank   # candidates under "the menu", ranked
hwai state:get
```

After `state:choices --rank`, `state:get` prints the tree (the candidates are the face's own, and differ from run to run):

```
[ ] 1 the dinner is planned (not refined)  AND
[x]   1.1 the guests (axiom)
[ ]   1.2 the menu  OR
[ ]     1.2.1 curry, quinoa salad, sorbet (p 0.71, next to try)
[ ]     1.2.2 pie, garlic bread, brownies (p 0.21)
[ ]   1.3 test: every dish is vegan and nut-free (not run)

Open. Next to try: 1.2.1 (p 0.71). Proved when 1 is refined and 1.3 passes on 1.2.1.
```

Check the candidate, record the run, then mark the goal refined once its children are all there:

```bash
hwai state:edit "every dish is vegan and nut-free" --status verified --tested "curry, quinoa salad, sorbet" --evidence "<what you checked>"
hwai state:edit "the dinner is planned" --refinement complete    # the last line now reads: Proved.
```

A face may propose a single candidate. `--rank` then stops with exit code 1 and charges nothing for the ranking: the candidate is written, and one candidate needs no ranking, so test it as it is.

`--and` and `--or` take the parent's key. Give a test an `--and` parent too, or it shows as a root of its own. A fact the user stated is an axiom only when it is added with `--said` carrying their words; adding `--said` later links the words but does not make it one. Never use `--origin human` without `--said` carrying the human's own words: the box would count as something they said when they did not. `--role test` marks a test, so don't start its key with "test:". Record a run with `--tested "<candidate>"` when the test reads an OR candidate; a test that reads a plain premise is recorded with `--status` and `--evidence` alone. **The face sees only the premise and what it reads through `--on`,** so link the facts it needs (here, the guests) before you ask `state:choices`. Read each candidate's description, not just its name: if a name comes back generic, rename it to what it is with `state:edit "<name>" --key "<what it is>"`.

### Premises

A causal state is a graph of premises, called `items` in the CLI. Each premise has:

- **key:** a unique name, in plain words.
- **value** and **description:** what it holds, and what it is, in a line.
- **role:** `goal` (to be proved), `test` (true or false of the finished work), or none (a fact).
- **parent:** the premise it refines, either as an AND sub-goal (`--and`: all children must hold) or as an OR candidate (`--or`: one is enough).
- **on:** premises it reads as inputs. They support it without refining it.
- **status:** `stated`, `verified`, `assumed`, `unresolved` or `invalidated`.
- **await:** what it waits on: `human`, `environment`, a test's key, or `none`.
- **origin:** `human`, `agent`, `tool` or `web`.
- **said:** the human's own words it comes from.
- **refinement:** `complete` or `incomplete`.
- **p:** for an OR candidate, how likely it is to work, as a decision ranked it.

A causal link you have not verified is a hypothesis. Say so when a conclusion depends on one.

Keep the state honest and current as information arrives, tasks are assigned, tests run, and the environment changes, including when a human gives new instructions. Every state command returns a summary and next-step hints generated from the tree's structure.

### Refinement and completeness

Refining a goal premise decomposes it into a probabilistic AND/OR tree. The leaves are atomic: a test, or something that needs input the state doesn't contain, such as a human answer, an environment fact, or a pending test result.

`refinement` is set per premise: `complete` means its children are enough. You set it, with `state:edit --refinement complete`, when you judge the children are enough. A goal is **completely refined** when every premise in its tree that has children is `refinement=complete`, so that the tree ends in leaves.

The tree works as a proof structure. Truth flows upward through the logic: an AND node holds when all its children hold, and an OR node holds when any one does. **A goal is reached when the leaves required by its completely refined tree are all verified.**

Probabilities rank OR candidates so you know what to try first. They never establish truth. Only verification does, through a passing test or the human's confirmation. A failing test invalidates a candidate, and the next one becomes the one to try.

**Prove a candidate through its tests, not by editing it.** Choosing a candidate does not prove it, and neither does its rank. Give the choice a test that reads it, run the test, and record the run on the candidate: `hwai state:edit "<test>" --status verified --tested "<candidate>" --evidence "<what the run showed>"`. The candidate is then proved by the server. Setting a candidate's own status to `verified` with its rank as evidence skips the check the state exists to make.

A premise with children stays open until its refinement is complete, even when every child is proved. Changing a goal's value sets its refinement back to incomplete.

Mark `--refinement complete` only when you judge the children are enough (see [Refining a goal](#refining-a-goal)).

### Discerning

Discerning is the process of completely refining a goal and then verifying a necessary and sufficient set of its leaves. Use it for tasks with no one right answer (such as tradeoffs), for cornerstones of larger tasks, and wherever proof matters. Skip it for rote or trivial work.

**What goes in the goal.** The goal holds what the user wants and the conditions they set. Leave out instructions about your own work, such as a budget for paid tools or where to save files: a face reading the state would take them as conditions of the task.

**Goals and conditions.** Give `--role goal` only to what still needs breaking down. A condition you will check with a test (it fits in three hours, every dish is nut-free) is a plain premise under its parent, with a test that reads it (`--on`). A goal with no children stays open, however its tests turn out.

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

**The face will always find something.** In a test of eight splits it named the real gap in 7 of the 8 replies on splits with one, and it also named "missing" conditions for every split that was already complete, never once saying "nothing missing". So read the answer as candidates, not a verdict. Judge each one, and add it (as a condition or a test) only when the goal's own wording requires it; otherwise leave it. That keeps invented gaps from turning into endless sub-conditions. The reply is written to the state's log, and the call is billed like any chat.

**Decide and choices do not check a split.** A yes-or-no decide query asking whether the parts make the goal true passed incomplete splits at 87% to 99%. Use decide for quick picks and for ranking routes, never to show a split is complete. Choices, asked what a plan leaves out, proposes actions: it is a proposer, not a checker. Only a test with evidence verifies a premise. Mark the goal complete (`state:edit "<goal>" --complete`) when you judge the children are enough.

**Ranking routes.** Under an OR, `state:decide "<key>" --face @owner~face` ranks the candidates by how likely each is to work. To ask it yourself, give `maestro:decide` an `--option` per route and ask which one settles the goal on its own and is most likely to work. A ranking says what to try first. It never rules a route out.

**The tree is yours.** Where a split is wrong, fix it: `state:edit "<key>" --op and` (or `--op or`) switches all of a premise's children between sub-goals that are all needed and alternatives where one settles it; `state:edit "<key>" --and "<parent>"` (or `--or`) moves a premise under another parent, keeping its own children; `--needs` says exactly what a premise needs; `state:edit` changes the rest.

**A premise you no longer need:** delete it (`state:delete "<key>"`). The log keeps it. Do not park it under another premise.

### Halting

After each query, every open box falls into one of three groups:

- **Something you can settle now:** refine it yourself (add what it needs), run its test, or weigh its candidates.
- **Something to wait for:** it awaits the environment or a running test.
- **Something only the human knows:** it awaits their answer.

Waiting on one branch never blocks work on the others. "Proved" means what is written under the goal holds, not that enough has been written. Before treating a goal as done, check that it is marked complete (`refinement complete`) and that its conditions and its test are in. The work is done when the root is proved and that holds. Short of that, stop when every open box is waiting on something. Ask the human only for what only they can tell you.

### Choices, decisions and the record

- `hwai state:choices` asks a face to propose candidates for an open premise (abduction).
- `hwai state:decide` ranks them by how likely each is to work (induction). It ranks and never prunes.
- `hwai state:edit` records test results.
- `hwai state:add --jsonl <file>` adds many premises in one call, which keeps a large state cheap to build.
- `hwai state:items` lists the history of every decision and write.

Nothing yet restores the tree to an earlier point. Read the history with `state:items` and work from the current tree.

**What choices is for.** Choices is a cheap, fast brainstorm of competing approaches. It shines on hairy problems with no single right answer, where the options trade off against each other: the ones that sit on a Pareto frontier. It can be used in other ways, and with no question it gives the question a face would ask first. It is not for listing the parts a goal needs: that is refining, and it is yours.

**Who does what.** You manage the tree: you plan, refine, record evidence and keep it honest. The server keeps status honest, from the formula and the tests. A face gives a point of view, decide gives a quick, cheap decision, and choices gives the question a face would raise, or the question and its options.

### Dispatch and parallel work

Once a goal is refined, each leaf is a small, well-defined piece of work that can go to the model that suits it.

1. **Shape the tree with your strongest model.** Refinement is where judgement matters most.
2. **Route the leaves.** A chat model returns text only: it cannot run commands or read files, so send it only pieces whose whole input fits in the message, and apply its output yourself. Give simple pieces to small, cheap models, hard pieces to stronger models, or keep them yourself. `state:choices` and `state:decide` write candidates and rankings into the state, so each decision stays on the record.
3. **Claim branches for subagents.** `hwai state:claim "<key>" <name>` gives a branch to one agent, so several agents can work in parallel without overwriting each other.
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

In the CLI, `maestro:choices` and `maestro:decide` take the state as `--state` or `--state-file`, and `maestro:chat` as `--message`, `--file` and `--system`.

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
| choices  | `choices`                                                                       | `hwai maestro:choices`                      | a state as text (`--state`, up to 3,000 tokens), optionally a question. Over HTTP: `state` (text); the question is `instructions`; the cap is `max_choices` | one or more options, up to `max_choices`, strongest first, each a short name and a sentence. A face may propose only one. Without a question, the face proposes the question it would ask. |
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


| file                       | covers                                                                                         |
| -------------------------- | ---------------------------------------------------------------------------------------------- |
| `references/API.md`        | building with the HTTP API: docs, auth, hosts, error codes                                     |
| `references/ACCOUNT.md`    | sign-up, keys, plans, spending caps and cost                                                   |
| `references/QUICKSTART.md` | from nothing to a first answer: install, sign up or in, a key, your own face, a first question |
| `references/SETUP.md`      | installing `hwai`, keys, and the plugin hooks for Claude Code and Codex                          |
| `references/STATES.md`     | the causal state in full: reading the tree, refinement, every `state:` command                 |
| `references/FACES.md`      | distilling, compiling, finding, combining and sharing faces                                    |
| `references/MODELS.md`     | the decoders you can name, the encoder's two speeds, and how to choose among them              |
| `references/cookbook/me-dev.md` | building `@you~me-dev`, the user's developer face, from their sessions and instruction files, to make taste calls while they are away |
| `references/cookbook/rapid-prototyping.md` | building from a loose goal while the user reacts, with the causal state as the living design |
| `references/cookbook/nlsp.md` | autonomous circuits: choices, then a decision, then chat, each steered by a face; LangGraph wiring |
