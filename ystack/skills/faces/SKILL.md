---
name: faces
description: >
  Find, make, compile and share faces: points of view compiled from source texts, named
  `@owner~alias` (`hwai face:*`, `hwai media:list`). Use when a task needs a judgement and you
  must pick a face for it, when someone wants a face of an author, a role or a craft, of their own
  writing (the `me` face), or of lessons learned from past runs, when compiling documents or
  transcripts into a face, or when sharing or publishing one. For writing in a person's voice use
  voice; for several faces at once use groups.
---
# Faces

A face is a point of view compiled from a body of source texts. It decides which causes Maestro finds in what you send. Faces are compiled, not trained: make one when a task needs it, add sources at any time, and use it with every decoder.

**Reads:** `hwai face:list`, `hwai face:get`, `hwai face:sources`. **Writes:** faces and their sources on the account. Compiling is paid, per source token.

## What a face can hold

- **A person:** their writing, talks and interviews, so you can ask what they would do.
- **A role or a craft:** the judgement of a good editor, auditor or home cook.
- **The account owner:** their own `me` face, from their writing. Before you interrupt them, a decision under `me` can guess what they would say: act on it as a guess, and check it with them when it matters. For their taste as a developer, see `references/me-dev.md`.
- **Your own lessons:** what worked and what failed in your runs, written in the first person.
- **A dispatcher:** which model suits which work (the **dispatch** skill).

A face is not a system prompt, not a document pasted into context, and not a tuned copy of a model. It shapes how Maestro reads each input and steers what the decoder produces.

## Find one

```bash
hwai face:list --for "<the judgement you need, in plain words>"     # yours, best fit first, each with a fit from 0 to 1
hwai face:list --for "<the judgement>" --public --limit 20          # published faces too
hwai face:list --public --search "<words>" --sort usage
hwai face:list --seed                                               # the published role faces, @seed~<role>
hwai face:get @owner~alias
```

`--for` ranks and never filters, and the fit is a rough guide: a face made for the task has scored about 0.7 to 0.85, an unrelated one about 0.4 to 0.5. A weak fit is fine for one view from the **choices** skill; to ask what a split leaves out (the **refine** skill), make or pick a face that fits well. Each branch of a causal state has its own task, so its best face can differ from the root's. Your own faces are listed by alias alone but are always written with your username when used: `@<username>~alias`.

## Make one

```bash
hwai face:create --name "<Name>" --alias <alias> \
  --description "<what the face is>" --specialty "<what to use it for>"
hwai media:list                                                      # the kinds of writing a document can be
hwai face:compile <alias> --file notes.md --medium <medium>
hwai face:compile <alias> --file profile.md --medium <medium> --perspective third-person
hwai face:compile <alias> --file interview.txt --kind thread --face-speaker "<their label in the file>"
hwai face:sources <alias>
hwai face:compile:status --watch                                     # compiles in flight
```

- **Description and specialty** are what `--for` matches a task against. Write them as what the face is good for, in the words someone would use when looking for it.
- **A face is only as good as its sources.** Give it writing where the judgement shows: how the author decides, what they weigh, what they refuse. For lessons, write each in the first person as what happened and what you learned.
- **A document** (`--kind doc`, the default) is one author's own writing; every word is read as theirs. Name its `--medium` exactly as `media:list` gives it (`other` when none fits), and ask when you do not know: a wrong medium is never flagged. `--perspective third-person` marks writing about them, not by them.
- **A thread** (`--kind thread`) is a conversation, interview or transcript. `--face-speaker` names the one speaker who is the face. Never compile a transcript with several speakers as a document.
- **Text only:** text files, PDF and Word documents. Audio and video are refused; compile a transcript.
- **Compiling takes a while** and may have a scheduled start. `--rush` starts it as soon as possible at a higher rate; `--no-wait` returns at once. A face runs at most three compiles at a time. A compile that went wrong is undone with `hwai face:doc:reset <id>` (the document is kept for a later compile).
- **Every account has a face aliased `me`.** Compile the account owner's own writing into it and do not create another.
- A face with nothing compiled is refused by choices and decisions (409). Chat still replies, from its name and description only: never record that as the face's judgement.
- To write in the person's own voice, the **voice** skill builds a style from their writing.

## Share one

```bash
hwai face:share <alias> --list                  # who has it
hwai face:share <alias> --add <username>        # chat access for named accounts, and nothing else
hwai face:unshare <alias> --from <username>
hwai face:publish <alias>                       # every account can use it
hwai face:unpublish <alias>
```

**Ask the account owner before `face:publish`, `face:share` and `face:delete`, every time.** A face made from someone's writing is theirs to decide about: do not publish or share it without their word. Others name a shared face with its owner: `@<you>~alias`.

**Next:** **choices**, **decide** or **chat** to use the face; **groups** to use several together; **refine** to ask what a split you wrote leaves out.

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
