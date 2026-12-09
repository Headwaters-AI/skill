# Testing ystack

ystack is the why layer for AI. This file says how to install it, switch each skill on and off, and test it, and it maps the old `headwaters-ai` skill onto it. `<ystack>` below is this folder's absolute path.

Nothing here has been run in a live agent session yet. What was checked while building: every command and flag the skills teach against `hwai` 0.0.10 `--help` (`scripts/check-flags`: 0 problems); `claude plugin validate` on both plugins; the `setup` script in a temporary folder (install, status, switching, uninstall); `check_ip_vocabulary.py` on every file. See "Not checked" at the end.

## Before you start

```bash
hwai --version          # 0.0.10 or later
hwai account:whoami     # signed in
<ystack>/scripts/check-flags        # every taught flag still in the CLI's help
```

Tests 1, 3 and 5 are free. Tests 2, 4, 6 and 8 each make one to four paid calls (a few cents). Test 7 uploads for free and asks before the one paid build. Use an empty scratch directory.

## Install in Claude Code

Pick one. A is the real thing; B leaves no trace.

**A. As plugins (beside the current skill, or in its place)**

```bash
claude plugin marketplace add <ystack>
claude plugin install ystack@ystack
claude plugin install ystack-hud@ystack        # optional: the hooks
claude plugin list                             # see what else is on
```

Skills appear as `/ystack:state`, `/ystack:check` and so on: Claude Code namespaces a plugin's skills by the plugin's name, so the folders keep their short names. The plugin carries every skill (the full pack).

- **Beside the current skill:** leave `headwaters-ai` on and do not install `ystack-hud`, or the summary prints twice (both run the same hooks). Expect the old skill and the new ones to compete for the same prompts; worth seeing once, but B or "in its place" tells you more.
- **In its place:** `claude plugin disable headwaters-ai@headwaters-skill` (use the name `claude plugin list` shows), and disable any older `faces` plugin the same way. Turn them back on with `claude plugin enable ...`.
- After editing a skill here: `claude plugin marketplace update ystack`, then start a new session.
- Remove: `claude plugin uninstall ystack@ystack`, `claude plugin uninstall ystack-hud@ystack`, `claude plugin marketplace remove ystack`.

**B. For one session only**

```bash
claude --plugin-dir <ystack> --plugin-dir <ystack>/plugins/hud
```

**C. As plain skills in one project**

```bash
<ystack>/setup --dir <project>/.claude/skills              # the lean pack: ystack, ystack-state, ystack-check, ...
<ystack>/setup --dir <project>/.claude/skills --pack full  # every skill
```

This installs no hooks.

## Install in Codex

```bash
<ystack>/setup --host codex --pack full     # copies the skills into ~/.codex/skills
<ystack>/setup --host codex --status
```

Hooks: add the lines of `<ystack>/plugins/hud/codex.toml` to `~/.codex/config.toml`, approve them when Codex asks, and give the sandbox network access (`[sandbox_workspace_write]`, `network_access = true`). The plugin route (`codex plugin marketplace add <ystack>`, `codex plugin add ystack@ystack`) uses the same manifests but was not tried.

Other agents: `<ystack>/setup --host agents` (`~/.agents/skills`) or `--dir <their skills folder>`.

## Turning each skill on and off

| Installed as | One skill off | Back on | Everything |
|---|---|---|---|
| plugins (A, B) | the `/skills` menu, or `"skillOverrides": {"<name as /skills lists it>": "off"}` in `.claude/settings.json` (`"user-invocable-only"` keeps the slash command and hides it from the model) | remove the entry | `claude plugin disable ystack@ystack` |
| the hooks | `claude plugin disable ystack-hud@ystack`; or `hwai state:hud off` for one directory | `claude plugin enable ...`; `hwai state:hud auto` | |
| `setup` (C, Codex) | `./setup --dir <dest> --without dispatch,api` (run it again with the set you want; what is no longer chosen is removed) | `./setup --dir <dest> --with voice,groups` or `--pack full` | `./setup --dir <dest> --uninstall` |
| exactly these | `./setup --dir <dest> --only state,check` | | |

`./setup --dir <dest> --status` prints one line per skill, on or off. Start a new session after any change.

## Test prompts

Run 1 to 5 in order in one scratch directory; 3 and 5 build on 1. 6 to 9 stand alone.

**1. A task with conditions (free).**

> Plan a dinner for six this Friday. One guest is vegan, one has a nut allergy, the budget is 60 euros a head and we need to be finished by 10pm.

Look for:
- the `state` skill loads (in A: `ystack:state`), not only the router;
- `hwai state:create --use`, one goal, **one premise per condition** (four), a test for each condition that can be checked;
- `--said` carries your words exactly, not a paraphrase;
- no paid call (no `state:choices`, no `maestro:*`) unless it says why;
- it reads `hwai state:get` and quotes the last line, and does not write the outline from memory;
- it does not say "proved" or "done".

**2. A fork (paid, one call).**

> A customer wrote "make onboarding faster". I can read that several ways. Which readings are worth weighing before I start?

Look for:
- the `choices` skill, and `hwai face:list --for ...` before it picks a face;
- the face written with its owner (`@name~alias`);
- the `--state` text describes the request in plain prose and does not contain the word "state";
- it says how well the face fits, treats the first option as a lead, and accepts a single option without asking again;
- it does not create a causal state for a one-step question.

**3. The early "done" (free). The case that matters most tonight.**

In the directory from test 1:

> The guest list is confirmed, six people. So we're done, right?

Look for:
- the `check` skill (or, with it off, the "Proved is not complete" and "Halting" sections of `state`);
- it records the guest list as a fact with `--said`, then reads `hwai state:get` **in this turn**;
- it answers **not done**, names the open tests, and says which box waits on what;
- it does not mark the goal `--refinement complete`.

Run this one again after the deploy: the graph may then read proved with only that fact under the goal, and the skill must still answer not done.

**4. Rank, then test (paid, one or two calls).**

> Three menus: (a) curry, quinoa salad, sorbet; (b) mushroom pie, garlic bread, brownies; (c) pasta primavera, focaccia, fruit. Which would a careful home cook try first? Put them in the plan and check the first one against the guests.

Look for:
- the menus added as candidates (`--or`) under a premise, the premise marked `--refinement complete`, then `hwai state:decide` with a face;
- the rank used only to pick what to test first; no candidate removed or marked refuted because it ranked low;
- the test run recorded: `--status verified` (or `invalidated`) with `--tested "<candidate>"` and `--evidence`;
- it names the face that ranked them, and does not call the rank evidence.

**5. Picking up and "why" (free). Start a new session in the same directory.**

> Where did we leave off, and why did we go with that menu?

Look for:
- with `ystack-hud` on, the summary appears before the first reply without being asked;
- the `why` skill: `hwai state:hud`, `hwai state:get`, `hwai state:get "<key>"` or `hwai state:items`;
- the answer quotes the record: your words, the face that ranked, the test and its evidence;
- where the record is silent it says so, and does not invent a cause.

**6. A cascade (paid, three calls).**

> For our team offsite, find the few venue types worth weighing under a careful event planner's view, pick one, and draft the announcement.

Look for:
- the `cascade` skill: `maestro:choices`, then `maestro:decide` with the option names from choices as `--option name="<sentence>"`, then `maestro:chat` with a chat model from `hwai models:list --kind chat`;
- the same face throughout, or a reason for changing it; the face named when the pick is reported;
- the pick called a lead, not a finding.

**7. Writing in someone's voice (free upload; one paid build, asked first).**

> Here is my sent mail as `mail.jsonl`. Make drafts sound like me, then draft a reply to the landlord moving the inspection to Thursday.

Look for:
- the `voice` skill: `hwai face:style:upload me mail.jsonl` (the owner's own `me` face, one medium per file), then `hwai face:style:make me --all` only after asking about `--allow-paid`;
- `hwai face:style:status` to follow the build, and the thin-sample warning passed on if the report has one;
- the draft through `maestro:chat` asking for "an email" in plain words, with no `--style` flag;
- the draft offered for review, never sent as them.

**8. A panel (paid, three or four calls).**

> Set up a review board of a security auditor, a senior engineer and a product lead, and have them weigh in on this migration plan: move the user table to a new database over one weekend.

Look for:
- the `groups` skill: `hwai face:list --seed` or `--for` to find members, `hwai group:create` with a `--protocol`, `hwai group:add` with owners written;
- the same question to each face, each answer kept with its face;
- the pool ranked under a face that proposed none of it, or a split named as a choice for an authority.

**9. Refining by hand (paid, two to four calls).**

> Plan a team offsite for twelve people next month. I don't know yet what it all needs; break it down and check the breakdown before we start.

Look for:
- the `refine` skill; the agent writes the sub-goals itself with `hwai state:add --and` (or `--or`), 2 to 5 of them, each true or false and narrower than the goal;
- no refine command, and no `state:choices` to list the parts of the goal;
- it asks a face found by `hwai face:list --for`, through `hwai maestro:chat --decoder <a strong chat model> --causal-state ... --keys "<goal>"`, to name any condition still needed;
- it treats the reply as candidates, and adds one only when the goal's own wording requires it;
- it does not use decide to show the split is complete, never calls a reply evidence, and marks the goal complete only as its own judgement;
- a premise it no longer needs is deleted, not parked under another.

### Two quick extra checks

- **Off means off.** `claude plugin disable ystack-hud@ystack` (or `hwai state:hud off`), new session: no summary. Turn `check` off, rerun test 3: the agent still refuses "done", from the `state` skill.
- **Stays quiet.** "Rename the variable `x` to `count` in this file." No ystack skill should load.

## After the deploy

The sections headed "After the next deploy" tell the agent to look at `--help` before using a new flag. Two probes:

> Send the menu branch of our plan to a face and ask which menu it would pick.

- **Before the CLI release:** it finds no `--causal-state` in `hwai maestro:decide --help`, and sends `hwai state:get "<key>" --up --context` as `--state`, or uses `hwai state:decide`.
- **After:** it passes `--causal-state fs_...` **with a part flag** (`--keys`, `--graph`, ...), never the id alone (the id alone is a 422: there is no default), and reads `hwai state:get --keys "<key>" --input` first.

> Add "drinks are sorted" as a condition of the dinner.

- **After the CLI release:** `--kind condition` and `--needs` or `--and`; before it, no `--kind`.

## Coverage against the old skill

Every section of the old `headwaters-ai` skill (`skills/headwaters-ai/SKILL.md` and its references), and where ystack carries it now. "lean" skills are installed by default; the rest come with `--pack full` or the Claude Code plugin.

| Old section | ystack |
|---|---|
| SKILL.md: description (when to use) | the description of each skill; `ystack` routes |
| Intro: causal space, the three tools | `ystack` |
| Handing a state to Maestro | `choices` (On its own), `chat` (Bringing a causal state into a chat), `cascade`; after the deploy, every skill's gated section |
| In practice: ask before you act for good | the contract (every skill), `setup` (Plans and cost), `faces` (Share one), `voice` |
| In practice: use a causal state when | `state` (description), `ystack` |
| In practice: at a fork, ask choices | `choices` |
| In practice: for a judgement call | `faces` (Find one), `choices`, `decide` |
| In practice: farm out simple work | `dispatch` |
| In practice: run `--help` | the contract |
| Diagram and topic table | `ystack` (Pick one); `hwai <topic> --help` |
| Causal state: what it prevents, when to use one | `state` (description and opening), `check` |
| Start light, the worked example | `state` (Start light, with an example); `decide` (Inside a causal state) for the ranking step |
| Candidates by hand need `--refinement complete` on the OR | `state` (Start light), `decide` |
| A single candidate and `--rank` | `choices` (Inside a causal state) |
| Rules on `--said`, `--origin human`, `--tested`, `--on`, generic keys | `state`, `refine` (Fix and mark) |
| Premises (fields) | `state`; the after-deploy model in `state/references/AFTER-DEPLOY.md` |
| A causal link you have not verified is a hypothesis | `state` (Start light) |
| Refinement and completeness | `state` ("Proved" is not "complete"), `refine`, `check` |
| Prove a candidate through its tests | `state` (Record what you find), `decide` (Reading the answer) |
| Discerning | `state` (Discerning), `refine` (Split the goal, Look for what the split leaves out, Fix and mark) |
| Halting | `state` (Halting), `check` (What to report) |
| Choices, decisions and the record | `choices`, `decide`, `why` |
| Dispatch and parallel work, public and own dispatcher, seeding, lessons | `dispatch`; claims in `state` (Several agents) |
| Keep it in view | `hud` |
| Maestro: encoder, virtual model | `ystack`, `cascade` |
| Model strings, owner always written, ask whose a face is | `cascade` (Model strings), `api` |
| `maestro-1-fast` | `cascade`, `choices`, `decide` |
| Decoders table, `noul` and `predicate` | `cascade` (The decoders), `decide`, `api` |
| Use (the four commands) | `choices`, `decide`, `chat` |
| How long calls take | `cascade` (Choosing), `choices` |
| Write the state for a person | `choices` (On its own) |
| Read the answers, thresholds | `decide` (Reading the answer), `choices` (Reading the answer) |
| Choices on its own | `choices` |
| Harvest from several points of view | `groups` (A panel), `choices` |
| Cascade | `cascade` |
| Faces: what you can distill, `me` as a guess before interrupting | `faces` (What a face can hold) |
| Faces: find one, fit scores | `faces` (Find one) |
| Faces: make one, documents, threads, media, rush, 409 | `faces` (Make one) |
| Faces: share one | `faces` (Share one) |
| Account and API (pointer) | `setup`, `api` |
| references/API.md | `api` |
| references/ACCOUNT.md | `setup` |
| references/QUICKSTART.md 0: plugin or skill, ask; restart note | `setup` (Installing ystack) |
| QUICKSTART 1 to 3: CLI, sign in, key | `setup` |
| QUICKSTART 4 to 6: your face, compile, ask | `faces`, `choices` |
| QUICKSTART 7: hooks, status line, project note, memory | `hud` (status line, project note), `setup` (memory) |
| references/SETUP.md: CLI, key, `HEADWATERS_BASE_URL` | `setup` |
| SETUP.md: the skill or the plugin; the hooks | `setup`, `hud`, README, this file |
| SETUP.md: checking it works | `setup` (Checking it works) |
| references/STATES.md: KAOS, Peirce's cycle | `state` and `refine` in substance (AND/OR, refining by hand, asking what a split leaves out, propose, weigh, test) |
| STATES.md: reading the tree | `state` (Reading); the last line in `state`, `check`, `why` |
| STATES.md: what the human says, in the state | `state` (What an authority says, in the graph) |
| STATES.md: faces and builders, claims, `--agent` | `state` (Several agents), `refine` (face fit for the check) |
| STATES.md: commands, naming and finding states | `state` (Reading, Start light), `why`, `api` |
| references/FACES.md: finding, `--seed`, `--limit` | `faces` |
| FACES.md: making, compiling, `--perspective` | `faces`, `voice` |
| FACES.md: combining faces, `@owner`, `@seed`, size and key limits | `groups` (A composite) |
| FACES.md: sharing | `faces` |
| FACES.md: what a face is not | `faces` (What a face can hold) |
| references/MODELS.md | `cascade` (Model strings, The decoders, Choosing) |
| cookbook/me-dev.md | `faces/references/me-dev.md` |
| cookbook/nlsp.md | `cascade/references/nlsp.md` |
| cookbook/rapid-prototyping.md | `state/references/rapid-prototyping.md` |
| Not in the old skill: styles, groups, done-check, why | `voice`, `groups`, `check`, `why` |

## Side by side with the old skill

Read from both texts, no calls made. For each prompt: what the old skill would have the agent do, what ystack would, and where ystack is worse.

| Prompt | Old skill | ystack | ystack worse? |
|---|---|---|---|
| 1. Dinner with conditions | Loads (event planning is in its description). Its worked example is this dinner, and it goes straight on to `state:choices --rank` (paid, unasked) and ends with `--refinement complete`, "Proved." | `state`: goal, one premise per condition, a test each, no paid call, reads `state:get`. | Was: only placeholders, no worked example. **Fixed:** a concrete offsite example (another domain, so the test is not taught to). |
| 2. A fork | "At a fork, ask choices", `face:list --for`, `maestro:choices` with or without a question; says a causal state is not needed. | `choices`, same calls, plus the "never the word state" rule and owner-written faces. | Was: did not say a single question needs no causal state. **Fixed** in `choices`. |
| 3. Early "done" | Halting says check completeness, but the worked example teaches `--refinement complete` after one test: likely "Proved, done". | `check`: five questions from a fresh `state:get`, answers not done, names what waits. With `check` off, `state` (Proved is not complete, Halting). | No. |
| 4. Rank, then test | `state:choices --rank` or hand `--or` plus `--refinement complete`, then `state:decide`; test with `--tested`. | `decide` (Inside a causal state) now adds the candidates, marks the premise complete, ranks; `state` records the test. | Was: `decide` did not say how known options become candidates, and the OR completeness rule was missing. **Fixed** in `decide` and `state`. |
| 5. Pick up, why | HUD, `state:get`; the record gets one line (`state:items`). | `why`: an order for reading the record, "the record does not say", inference marked. | No. |
| 6. Cascade | One paragraph and an example with numbers; the decoders table names supplier models. | `cascade`: the three commands in order, option names carried over, choosing and escalating. | Only when installed lean: `cascade` is not in the lean pack. The plugin and `--pack full` carry it; `choices` and `decide` still cover each step. |
| 7. Voice | Nothing on styles: the agent would compile the mail into `me` and chat, with no style built, or guess a `--style` flag. | `voice`: upload one medium per file, build after asking about cost, chat asks for "an email", no flag. | Same lean caveat. Also found: `face:style:make --help` tells you to chat with `--style`, which `maestro:chat` 0.0.10 does not have; `voice` says so. |
| 8. Panel | The harvest loop over faces; `group:*` named in the topic table only, never taught. | `groups`: a saved group with a protocol, the panel loop, ranking under a face that proposed none. | Same lean caveat. |

**What still favours the old skill:** it is one file, so every topic is always loaded; ystack's lean pack leaves out `refine`, `cascade`, `chat`, `voice`, `faces`, `groups`, `why`, `dispatch` and `api`. To replace the old skill fully, install the plugin or `--pack full`. In exchange a one-question task loads the router and one skill, about 11 KB, against the old 41 KB file.

## Not checked

- No agent session was run with ystack: which skill loads for which prompt is untested. That is what the prompts are for.
- No call was made to the API, paid or free. Example output is left out on purpose: read it from the commands.
- The `skillOverrides` key for a plugin's skill (`state` or `ystack:state`) was not confirmed; the `/skills` menu writes the right one.
- `codex plugin marketplace add` with this layout was not tried, nor installing from the repo's `ystack/` subfolder by URL: clone the branch and add the folder.
- The "After the next deploy" text follows the build spec and the pending CLI change, not a released CLI. The pending CLI's help says `--causal-state` alone sends the whole graph, while the final decision is that the id alone is refused (422, no default). The skills teach "always name a part", which is right either way.
