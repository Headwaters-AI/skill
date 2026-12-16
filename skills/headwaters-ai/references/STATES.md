# Causal state

Causal state lets you work under the direction of a human the way a mathematician works on a proof over time. The human gives you the problem, often in pieces. Maestro helps you assemble those pieces into a state: a probabilistic AND/OR tree that shows at once what you are trying to prove and how much of it is proved so far.

The tree follows goal-oriented requirements engineering (KAOS). A goal is refined into sub-goals that must all hold (AND), or into alternatives of which one is enough (OR). A refinement is complete when its children together are sufficient, and minimal when none of them can be dropped. Every box in the tree is proved, refuted or open, and truth flows upward: an AND is proved when all its children are, and an OR when any one is. Completeness is a separate flag, and it never changes a status: proved is not complete.

The work follows Peirce's cycle, with refinement before it:

1. Refine a premise into its children, which gives the tree its shape. This step is yours.
2. Propose candidates for an open choice (abduction).
3. Weigh them, to know which to try first (induction).
4. Verify with tests that are true or false of the finished work (deduction).

You write the children with `state:add --and` (all are needed) or `--or` (one is enough). To find what a split leaves out, ask a face through chat on a strong chat decoder to name any condition still needed (the skill's Refining a goal). It always names something, so treat the reply as candidates and add one only when the goal's own wording requires it. Decide does not check a split. `state:choices` helps with step 2 and `state:decide` with step 3.

The state also tells you where you are. Your commands, and hooks that run in the background, show you the tree with its checkboxes and a last line naming what still stands between you and a proved goal: what to refine, what to run, and where to wait. Waiting is how a branch pauses: on the human's answer, a test that is running, or something outside that has to change. The other branches go on.

Every task becomes part of a proof in progress. Your job is to complete it, and to keep it true as things change. That is truth maintenance.

## Reading the tree

The commands here need `hwai` 0.1.0 or later. `hwai state:get` prints the tree, one box per line. A dinner, after the first menu's test failed and the second passed (a live run):

```
[x] 1 the dinner is planned (not refined)  AND
[x]   1.1 the guests (axiom)
[x]   1.2 the menu (not refined)  OR
[-]     1.2.1 the curry menu (not refined)  AND
[-]       1.2.1.1 test: each guest can eat each dish
[x]     1.2.2 the pasta menu (not refined)  AND
[x]       1.2.2.1 test: each guest can eat each pasta dish

Proved.
```

- `[x]` proved, `[ ]` open, `[-]` refuted. The operator is written once, on the parent: AND or OR. A parent whose needs mix them shows the expression on its line (`needs 1.1 AND 1.2 AND (2 OR 3)`).
- The numbers belong to the view and change as the tree changes. Every command names a premise by its key, the text after the number.
- A fact an authority stated is an axiom: verified because they said it, and it is one only when it was added with `--kind fact` and `--said` carrying their words. Never add a box with `--origin human` and no `--said`.
- A box with children is proved by them: all of an AND, one of an OR. A goal or condition with nothing under it is open. A test is proved or refuted by its result, and sits under the premise it proves.
- **Proved is not complete.** `(not refined)` or `(refinement incomplete)` says no one has checked that the children are all the box needs: "Proved." on such a goal is not done. Look for what the split leaves out, add what is missing, then `state:edit "<goal>" --complete` when you judge the children are enough.
- An OR's candidates are listed highest p first. p is how likely each one is, which says which to try first; it never rules one out. A candidate is refuted when its test fails, or when an authority turns it down, and the next one becomes the one to try.
- A box that waits says on what: `awaits human`, `awaits environment`, or the test it waits for. A tasked box names who holds it.
- The last line is the whole state in one sentence: proved, refuted and why, or open, with the next candidate to try and the open boxes whose proof would prove the root. Each open box on that line is either something the state can settle (refine it, run its test, weigh its candidates) or something only the human knows, and waiting on one branch leaves the others free to go on.

`state:get "<key>"` shows one box and its branch the same way, then every message linked to it in full. `--query "<text>"` finds the boxes that best match by meaning.

**Reading by parts.** The parts a model call can read are read here too: `--graph` (every premise, with its kind, needs, status and context), `--log` (the log, newest first; `--limit`, `--after`, `--order asc`), `--keys "<key>"` (those premises and what relates to them), `--query "<text>"`, `--synopsis` (each goal, the facts, and what can be worked on now). `--at <log id>` reads them as they stood after that entry. `--input` prints the exact text a model would read for the parts named (`--chat` for the chat messages). To hand the state to a model, use `--causal-state <id>` with the same parts on `maestro:choices`, `maestro:decide` or `maestro:chat`, rather than pasting text.

**What a write says.** Every write answers with what it changed, the value it replaced (`was:`) and what it reopened (`Reopened by this: ...`): run the tests among them again. A change to anything a test reads reopens the test.

## What the human says, in the state

The human who set the task is the authority here: their words are ground truth.

- A task is a goal: `state:add "<key>" "<value>" --kind goal --said "<their words>"`. A condition they set on it (a budget, a deadline, a must) is a `condition` under it, `--and "<the task's key>"`, with a test under it (`--kind test --and "<the condition>" --reads "<the condition>"`) when it can be checked. Add the conditions before the facts: a goal whose only child is a fact reads proved at once.
- A fact they give (what they have, who is coming, what is true) is `--kind fact`, linked to their words with `--said`, placed under what needs it (`--and`).
- Their answer to a box that waits on them fills it: `state:edit "<key>" --value "<the answer>" --await none --said "<their words>"`. `--said msg_...` names a message of theirs already in the log.
- An explanation, a part of an answer or a metaphor is linked to the box it is about: `state:edit "<key>" --said "<their words>"`. It changes nothing else.
- A question about progress is answered from the tree; reading it writes nothing.
- A change to the task itself is a new value on its goal (`state:edit "<the goal's key>" --value "<new value>" --said "<their words>"`). It is no longer complete: check its children against the new value, and mark it complete again when they are enough. A new name is `state:edit "<key>" --key "<new key>"`; everything that named it follows.
- A candidate they turn down: `state:edit "<candidate>" --status refuted --said "<their words>"`. Their verdict outranks what the box needs; without `--said`, an agent's `--status refuted` on anything but a test is refused.

## Faces and builders

A face is an expert the state consults: it proposes the candidates of a choice, and steers the decisions that weigh candidates, and in chat names what a split may leave out. `hwai face:list --for "<the task>"` ranks the faces that fit a task; each branch has its own task, so its best face can differ from the root's. Every command that consults a face takes it as `--face @owner~alias` and is billed per call.

A builder is a subagent that works one branch. `state:task "<key>" <name>` gives it the branch: the box and everything under it, never its inputs. Give the task the prompt you gave the builder (`--prompt`), the virtual models it may call (`--model`, repeatable; whole, `@owner~face:maestro-1/<decoder>`, or any part: `@owner`, `@owner~face`, `<decoder>`, `@owner~face/<decoder>` and so on), the cookbooks it reads (`--cookbook`, repeatable) and rules for using them (`--rules`), so whoever reads the state sees what each builder was asked to do. Any write into the branch by anyone else is refused until the task is released (`state:task "<key>" --release`) or expires after 30 minutes, and the session-end hook releases every task its agent holds (`state:task --release --author <name>` does the same by hand). A builder writes with `--author <name>`. `state:get "<key>"` is the branch as a builder reads it.

A test result is recorded on the test: `state:edit "<test>" --status verified|refuted --context "<what the run showed, or the id of a log item>"`. The test proves the premise it sits under. A run that cannot happen yet is `--await environment`, or `--await "<the test it needs first>"`.

A write carries its author (`--author <name>`, shown as `author` in `--graph`).

## Who is in a state, and who else works it

A state's premises name the people and things they are about. Write a face as `@owner~alias` in a premise ("@you~investor approves the deck"): the state's read lists every face its premises name, with the keys that name each, so nothing has to be declared in advance. Tell Headwaters which of your faces a name, email, phone number or handle means with `hwai face:identity:add <face> email <address>`, and `hwai face:whois <address>` finds the face again, for example from the sender of a message.

A state is its owner's until shared. `hwai state:share --add <account>` lets another account read it, write it and take tasks on it; `--everyone` does that for every account. `hwai state:publish --yes` lets every account read it by its id and fork it, but not write it: a write is refused with a pointer to fork it. Only the owner renames, closes, shares or publishes it. Dropping someone from the share releases their tasks. `hwai state:watch` prints each write as it lands, so you can follow others working the same state.

Name a thing a premise is about (a deck, a contract, a build) as `#handle`: "#deck is approved by @you~investor". Never put a path or a URL in a premise; say where the thing lives with `hwai state:thing:location:add deck <url> --shared` (every reader sees it) or `hwai state:thing:location:add deck <path>` (only you see it). When the thing changes, record its new version: `hwai state:thing:version deck <content hash>`. Or tether it to a file or folder on this machine, only if the person wants every saved change to count: `hwai state:thing:feed deck <path> --every 15m --settle 30m` records a version when the content changes and has held for 30 minutes; `--off` untethers it, `--list` shows the tethers. Every premise read against an earlier version of it is open again until someone checks it and reads it again (`state:edit`). `hwai state:thing:list` shows each thing, the premises that name it, its versions and where it lives.

## Commands

```
hwai state:create --use                          a new state for this directory (.headwaters/state); it expires 30 days after it was last read or written
hwai state:create --name "Me" --face me          a new state, and point the face me at it (the face's state)
hwai state:use <id>|@you~me                      point this directory at a state, or at a face's state (the file keeps the state's id)
hwai state:get [--query "<text>"] [--json|--problog|--dot]   the tree and its last line
hwai state:get --graph|--log|--keys "<k>"|--query "<t>"|--synopsis [--at <id>] [--input [--chat]]   the parts a model reads
hwai state:add "<key>" "<value>"               a new box; refused if the key exists
    --kind goal|condition|fact|test   --needs '<expression>'   --and "<parent>" | --or "<parent>"
    --reads "<a>,<b>" (a test)   --said "<their words>|msg_..."   --context "<id or text>"
    --await human|environment|<test key>   --origin   --status   --description   --author <who>
hwai state:edit "<key>"                        changes only what it is given; refused if the key does not exist
    --value   --key "<new key>"   --kind   --needs   --reads   --status verified|refuted|open
    --said   --context   --description   --await ...|none   --note "<text>"   --complete|--no-complete   --author <who>
    --op and|or (all its children become sub-goals or alternatives)   --and|--or "<parent>" (moves it there)
hwai state:get "<key>" [--depth N] [--up] [--query "<text>"]   one box, its branch, and its messages
hwai state:delete "<key>"                      removes it and its edges; the log keeps it
hwai state:task "<key>" <who> [--prompt "<p>"] [--model <m>]... [--cookbook <c>]... [--rules "<r>"] | --release [--author <who>]   gives a branch to an agent, or releases it (--author: every task that agent holds)
hwai state:share --add <account> | --with <account>... | --everyone | --none | --list   who else reads and writes it (owner only)
hwai state:publish [--off] --yes                 every account can read and fork it by its id (owner only)
hwai state:watch [--json]                        print each write as it happens
hwai state:thing:list                            the #handle things its premises name, their versions and locations
hwai state:thing:version <handle> <hash> [--note "<what changed>"]   a new version; reopens what was read against the old
hwai state:thing:feed <handle> <path> [--every 15m] [--settle 30m]   tether it to a file or folder: changes become versions
hwai state:thing:location:add <handle> <uri> [--label "<l>"] [--shared] | location:remove <handle> <loc_id>
hwai state:choices "<key>" --face @owner~alias [--question "<q>"] [--rank]   candidates for it, from the face (one or more; --rank also ranks them, and stops at no charge if there is only one)
hwai state:decide "<key>" --face @owner~alias       ranks its candidates
hwai maestro:chat --face @owner~alias --decoder <a strong chat model> --causal-state <id> --keys "<key>" -m "Name any condition still needed for <goal>, given <parts>"   candidates for what a split leaves out (it always names some)
hwai state:hud [on|off|auto] [--goal "<key>"]     the three-line summary the hooks show
hwai state:close                                 ends the state for good: no more writes, and it can no longer be read (ask the user first)
hwai face:list --for "<task>"                    the faces that fit a task, best first
```

The older flags still work: `--role`, `--on`, `--tested`, `--evidence`, `--refinement complete|incomplete`, and the older status words.

**A face's state.** A face can point to one state: `hwai face:edit me --state fs_...` (or `hwai state:create --face me`), and `--state ""` clears it. Your `~me` face's state is your own map; a team's faces can all point to the team's state. Wherever a state goes (`--state-id`, `state:use`), a face written in full, `@you~me`, names the state it points to. Write the face in full: `me`, `~me` and `@~me` are refused (a shell expands a leading `~`). `hwai face:get` shows a face's state, and reading a state lists the faces pointing to it that you can see. Pointing a face at a state grants nothing: sharing a state never shares a face that points to it, and a state published to you stays read-only through your own face. A state a face points to does not expire.

**Naming and finding states.** A state takes a `name` (up to 128 characters) and a `description` (up to 1024) so it can be found again: `hwai state:create --name "Dinner party" --description "Planning a dinner for six on Friday"`, or later `hwai state:rename --name ... --description ...` (`""` clears one). `hwai state:list` lists your open states, newest first (`--limit`, `--after`, `--all`), and `hwai state:list --search "friday dinner"` finds the ones whose name or description holds every word (any case, up to 10 words, names first). In the API: `name` and `description` on `POST /v1/states` or `PATCH /v1/states/{id}`, and `GET /v1/states?q=...`. A key limited to some faces can create a state, write to it and name it in `--causal-state`, but cannot list, read, rename or close states (`403`).

`hwai state --help` lists every state command, and `hwai state:<command> --help` every flag.
