---
name: voice
description: >
  Write in a person's own voice: build a face's style from their own writing (emails, messages,
  essays), one style per kind of writing, and have chat apply it (`hwai face:style:*`,
  `hwai maestro:chat`). Use when someone wants drafts that sound like them or like a named
  author, wants to load a mail or message export, asks why a face's emails do not sound like the
  person, or wants to see, undo or delete a style. Not for what a person would decide: that is
  decide. Not for making the face itself: that is faces.
---
# Voice

A face judges like its author; a **style** makes it write like them. A style is built from the face's own writing in one **medium** (an email, an essay, a text message, and the rest in `hwai media:list`), and a face holds one per medium. Chat applies it on its own: it reads what each request asks for and, when that is one of the media, uses the face's style for it. Choices and decisions never use a style.

**Reads:** the face's documents and threads, `hwai face:style:versions`. **Writes:** uploaded writing, and style builds on the face. Uploading is free; a build is free on Connect or Pro with a linked account and is otherwise charged to credits (a few cents a medium), plus any compile it needs first.

## 1. Give the face its own writing

Only words the person wrote count. Writing about them compiles into the face but never into a style.

```bash
hwai face:compile <alias> --file essay.md --medium essay --perspective first-person
hwai face:style:upload <alias> mail.jsonl                         # a mail or message export: stored, not compiled, not billed
hwai face:style:upload <alias> chat.json --type thread_json       # one conversation as a single thread
```

- **One medium per upload file.** A file that mixes, say, email and text messages produces threads with no medium, and no style can be built from them.
- Each message needs `author` (`self` for the face, `other` for anyone else), `sender`, `date` and its text. The answer lists every refused line and the fields it accepts; `--strict` refuses the whole file on any bad line.
- For the account owner, use their `me` face. For anyone else, make the face first with the **faces** skill.

## 2. Build

```bash
hwai face:style:make <alias> --all --allow-paid                   # every ready source; --allow-paid where it is charged to credits
hwai face:style:make <alias> --source <id> --source <id>:email --allow-paid
hwai face:style:make <alias> --all --medium essay --no-wait       # returns a job id at once
hwai face:style:status <job id> --wait
hwai face:style:status --face <alias>                             # recent builds, when you have lost the job id
```

- **Ask the account owner before `--allow-paid`.** Without it a build runs only where it is free, or does not start.
- One build at a time per face and medium. A second is refused with the running job's id: wait for that one.
- A build has no minimum size, but a small sample makes a weak style. When the report says the corpus was thin, say so.
- On Connect and Pro, a style is also built on its own once a face has enough of its own writing in a medium (about 10,000 words for essays and papers, 15,000 for the rest). `hwai account:preferences` shows and changes this (`auto_style`, `auto_style_thresholds`).

## 3. Use it

```bash
hwai face:list --has-style                                        # faces with a built style
hwai maestro:chat --face @owner~alias --decoder <chat model> \
  -m "Write an email to the landlord asking to move the inspection to Thursday morning."
```

- **There is nothing to switch on.** Ask for the medium in plain words ("write an email", "a short text message", "an essay on ..."), and chat picks the style for it. A request for code, a sum or ordinary conversation gets no style. Sending a style or medium field to the API is refused.
- `hwai face:style:make --help` says to chat with `--style`; `hwai maestro:chat` in 0.0.10 has no such flag, and the medium is chosen for each request. Do not pass one.
- What comes back is a draft in their voice, not their words. Never send it as them, or record it with `--said`, without their go.

## 4. See, undo, remove

```bash
hwai face:style:versions <alias>                       # which style is in use for each medium
hwai face:style:revert <alias> --medium email          # back to the previous build of that medium; a toggle
hwai face:style:delete <alias> --medium email          # removes the build; the uploaded writing stays
```

Revert and delete take effect at once: **ask the account owner first**. To remove a style completely, delete that medium's documents and threads too (`face:doc:delete`, `face:thread:delete`), after asking.

## Rules

- A style made from a person's writing is theirs to decide about. Build one only from writing they gave you or agreed to, and never publish or share the face without their word.
- Do not write as a person to pass as them to someone who does not know.

**Next:** **faces** to make the face or add sources; **chat** for conversations with it.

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
