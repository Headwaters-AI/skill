# Writing decide and chat calls well

## A decision (`hwai maestro:decide`, `hwai state:decide`)

- `--option` makes the question a choice (at least two), `--level` a score (2 to 10 levels, lowest first), and neither a yes or no. `--type noul|choice|score` says it outright; `noul` is the name for a yes or no.
- Write each option as `name="description"`. The description is what the answer is judged against, so make it specific ("declines to sign", not "no"), and keep the options mutually exclusive: the probability is split among them.
- One judgement per question. For several at once, `--questions-file` takes 1 to 32.
- A probability ranks what to try first. It never proves and never prunes: only a test or an authority settles a premise.

## Chat (`hwai maestro:chat`)

```sh
hwai maestro:chat --face @owner~alias --decoder <chat model> -m "<message>" --thread <name>
hwai maestro:chat --threads                      # the threads kept on this machine
hwai maestro:chat --thread <name> --show
hwai maestro:chat --thread <name> --delete       # ask first
```

- **A thread is sent whole on every call,** so its cost grows with its length. Start a new one when the old context no longer matters.
- **A chat model returns text only.** It cannot run commands or read files: put everything it needs in the message, and apply its output yourself.
- **A face with nothing compiled still replies,** steered by its name and description alone. Never record that reply as the face's judgement.
- **The face's style is applied on its own** when the request asks for one of its media (`build-a-voice.md`).
- **A reply is a view, not a finding.** If it should count in a causal state, write a premise and a test; if an authority said it, record their own words with `--said`.

## Undoing a compile

`hwai face:doc:reset <doc id>` withdraws a document from the face and keeps it: what it contributed leaves the face, and it can be compiled again without uploading it again. Use it to undo a compile that went wrong.
