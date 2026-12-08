---
name: chat
description: >
  Talk with a face, or have text written as a face would write it, with `hwai maestro:chat`: a
  face steers a chat model of your choice. Use when someone says "ask <a face>", "talk to", "what
  would <a face> say", "write this the way <a face> would", wants a multi-turn conversation with a
  face, or names a model string such as `@owner~face:maestro-1/<chat model>`. For a short list of
  options use choices; for a ranked answer use decide; to make it sound like the person, voice.
---
# Chat

A chat call is a face steering a chat model. The face decides which causes matter in what you send; the chat model writes the reply in its own words.

**Reads:** your messages. **Writes:** a thread file on this machine when you use `--thread` (`~/.headwaters/threads/<name>.json`). It does not touch a causal state.

```bash
hwai models:list --kind chat                         # the chat models you can name, with prices
hwai maestro:chat --face @owner~alias --decoder <chat model> -m "<your message>"
hwai maestro:chat --face @owner~alias --decoder <chat model> --system "<instructions>" --file brief.txt --max-tokens 2000
hwai maestro:chat --face @owner~alias --decoder <chat model> --thread <name> -m "<first message>"
hwai maestro:chat --thread <name> -m "<next message>"       # goes on with the same face and model
hwai maestro:chat --threads                                  # the threads on this machine
hwai maestro:chat --thread <name> --show
```

- **The model string** is `@owner~alias:maestro-1/<decoder>`. Every face is written with its owner, yours too (`hwai account:whoami`). `"(@a~x | @b~y)"` composes two faces. `--fast` uses the faster encoder at ten times the price.
- **A thread** is sent whole on every call, so cost grows with its length. `--thread <name> --delete` removes one; ask first.
- **A chat model returns text only.** It cannot run commands or read files: put everything it needs in the message and apply its output yourself.
- **A face with nothing compiled still replies on chat,** steered by its name and description only. Do not record that reply as the face's judgement.
- **The face's style is applied on its own** when the request asks for one of the media (an email, an essay) and the face has a style for it. The **voice** skill builds one.
- **A reply is a view, not a finding.** If it should count for something in a causal state, write a premise and a test with the **state** skill. If an authority said it, record their own words with `--said`.

## Bringing a causal state into a chat

Today a chat call reads no causal state by itself. Send the part that matters as text:

```bash
hwai state:get "<key>" --up --context > branch.txt
hwai maestro:chat --face @owner~alias --decoder <chat model> --system "$(cat branch.txt)" -m "<your question>"
```

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai maestro:chat --help` lists `--causal-state`.

- `hwai maestro:chat --face @owner~alias --decoder <chat model> --causal-state fs_... --keys "<key>" -m "<the new message>"`. **Always pass a part flag** (`--graph`, `--log`, `--query`, `--keys`, `--synopsis`): the id alone is refused.
- It does not go with `--thread`: the causal state's log is the conversation. Send only the new message, and pass `--log` to have the earlier ones read.
- Your new messages and the reply are written into that causal state's log, the reply with its `why_` id. A message is a speaker's words, not an authority's, until a premise write marks it with `--said msg_...`.
- A bare model with a causal state is refused: it is read through a face.

**Next:** **faces** to find or make a face; **state** to record what should count.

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
