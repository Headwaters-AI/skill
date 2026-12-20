# Build a voice: write like the person

A face judges like its author; a **style** makes it write like them. A style is built from the face's own writing in one **medium** (an email, an essay, a text message, and the rest in `hwai media:list`), and a face holds one per medium. Chat applies it on its own: it reads what each request asks for and, when that is one of the media, uses the face's style for it. Choices and decisions never use a style.

Uploading is free. A build is free on Connect or Pro with a linked account, and otherwise charged to credits (a few cents a medium), plus any compile it needs first.

## 1. Give the face its own writing

Only words the person wrote count. Writing about them compiles into the face but never into a style. For the account owner use their `me` face; connected feeds (`feeds.md`) keep it supplied.

```sh
hwai face:compile <alias> --file essay.md --medium essay --perspective first-person
hwai face:style:upload <alias> mail.jsonl                         # a mail or message export: stored, not compiled, not billed
hwai face:style:upload <alias> chat.json --type thread_json       # one conversation as a single thread
```

- **One medium per upload file.** A file that mixes email and text messages gives threads with no medium, and no style can be built from them.
- Each message needs `author` (`self` for the face, `other` for anyone else), `sender`, `date` and its text. The answer lists every refused line; `--strict` refuses the whole file on any bad line.

## 2. Build

```sh
hwai face:style:make <alias> --all --allow-paid                   # every ready source; --allow-paid where it is charged to credits
hwai face:style:make <alias> --all --medium essay --no-wait       # returns a job id at once
hwai face:style:status <job id> --wait
hwai face:style:status --face <alias>                             # recent builds, when the job id is lost
```

- **Ask the account owner before `--allow-paid`.** Without it a build runs only where it is free, or does not start.
- A second build of the same face and medium while one runs is refused with the running job's id: wait for that one.
- A small sample makes a weak style. When the report says the corpus was thin, say so.
- On Connect and Pro a style is also built on its own once a face has enough of its own writing in a medium. `hwai account:preferences` shows and changes this.

## 3. Use it

```sh
hwai face:list --has-style
hwai maestro:chat --face @owner~alias --decoder <chat model> -m "Write an email to the landlord asking to move the inspection to Thursday morning."
```

- **There is nothing to switch on.** Ask for the medium in plain words ("write an email", "a short text message") and chat picks the style. A request for code, a sum or ordinary conversation gets none.
- What comes back is a draft in their voice, not their words. Never send it as them, or record it with `--said`, without their go (`write-for-someone.md`).

## 4. See, undo, remove

```sh
hwai face:style:versions <alias>                       # which style is in use for each medium
hwai face:style:revert <alias> --medium email          # back to the previous build of that medium
hwai face:style:delete <alias> --medium email          # removes the build; the uploaded writing stays
```

Revert and delete take effect at once: **ask the account owner first**.

## Rules

- A style made from a person's writing is theirs to decide about. Build one only from writing they gave you or agreed to, and never publish or share the face without their word.
- Never write as a person to pass as them to someone who does not know.
