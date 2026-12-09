# Faces

A face is a mask compiled from a body of source texts. Paired with Maestro, it steers choices, decisions and chat with the judgement those texts carry. This guide covers making, compiling, finding, combining and sharing faces.

## Finding a face

```
hwai face:list --for "<the judgement you need>"          # your faces, best fit first
hwai face:list --for "<…>" --public                      # with everyone's published faces
hwai face:list --public --search "<words>" --sort usage  # the most used published faces that match
hwai face:list --seed                                    # the official seed faces
```

`--for` ranks faces by how well their description and specialty fit the task, with a fit score beside each. The scores are rough guides, measured on only a few tasks: a face made for the task has scored up to about 0.7 to 0.85, and an unrelated one about 0.4 to 0.5. A weak best fit still gives one view worth having for choices; to ask what a split leaves out, make or pick a face that fits well. `--limit N` shows more than the top 10.

Each branch of a causal state has its own task, so its best face can differ from the root's.

## Making a face

```
hwai face:create --name "Home Cook" --alias home-cook \
  --description "An experienced home cook who plans meals for groups" \
  --specialty "Planning and cooking meals for groups of guests"
```

- **alias** is how the face is named in a model string: `@you~home-cook`.
- **description** and **specialty** are what `--for` matches against. Write them as what the face is good for, in the words someone would use when looking for it.

## Compiling sources into it

A face learns from its author's own words. Give it writing where the judgement shows: how they decide, what they weigh, what they refuse. A face is only as good as its sources.

```
hwai face:compile home-cook --file notes.md --medium essay
hwai face:compile home-cook --file interview.txt --kind thread --face-speaker "Sam"
```

- **A document** (the default kind) is one author's own writing. Every word in it is read as theirs. Say what kind of writing it is with `--medium`, spelled as `hwai media:list` names it (essay, email, speech, journal entry, script and the rest; `other` when nothing fits). A document cannot be compiled or imported without one. `--perspective first-person|third-person` says whose voice it is in.
- **A thread** is a conversation, interview or transcript. Name the face's speaker with `--face-speaker`; the other speakers are read as context, never as the face.
- **Never pass a multi-speaker transcript as a document.** Every word would be read as one author's.
- **More sources sharpen a face,** and a face can be compiled again with new ones at any time. For a dispatcher or any face of lessons, add each new lesson document and compile again.
- **Cost and time:** compiling is billed per source token and takes a while. `--rush` starts it as soon as possible, at a higher rate only if it starts before its scheduled start. A face runs at most 3 compiles at once; more wait their turn. Plans include a monthly compile allowance. `hwai face:compile --help` lists the status and pause commands.

A face can be used as soon as something in it is compiled. A face with nothing compiled answers `409` on choices and decisions; chat still replies, steered by the name and description only, so do not take that reply as the face's judgement.

## Combining faces

Faces combine in the model string, with boolean operators: `(@you~home-cook | @someone~sommelier):maestro-1/<decoder>`. Combining is for when two faces together cover a judgement that neither covers alone.

An account alone, with no face name, is every face of it you may use: `@you:maestro-1/<decoder>` is all of yours, and `@someone` is their published faces plus those shared with you. It is a composite, so it has no name or personal facts of its own: no face's name speaks for it, and no `me` face is needed. If none of the account's faces is usable it answers `404`, "name a face". It works inside a formula too: `(@you - @you~drafts):maestro-1/<decoder>`. One request can combine only so much; over that, or for a formula too large, the answer is a `422` asking you to select fewer faces, so name the faces you want. A single face is never refused for size. An API key limited to some faces must allow every face a request combines, or it answers `403` naming the ones it lacks; `owner:*` in a key's allowed faces covers all of that owner's faces.

No face at all runs as `@seed`, every seed face together (the professional roles Headwaters publishes, such as `@seed~senior-software-engineer`): `maestro-1/<decoder>`, or a served model id alone, becomes `@seed:maestro-1/<decoder>`, and the response's `model` says so. The seed faces change over time, so `@seed` may answer differently from one day to the next; name a face when you need the same judgement each time. A key limited to some faces must allow `seed:*` for a faceless call, or it answers `403`.

## Sharing

```
hwai face:publish home-cook     # list it in the public catalog, for everyone (ask the user first)
hwai face:share home-cook ...   # give it to chosen accounts
```

`face:unpublish` and `face:unshare` undo them. Others name a shared face with its owner: `@you~home-cook`.

## What a face is not

A face is not a system prompt or a document pasted into a model's context, and not a fine-tuned copy of a model. It is a mask over Maestro: it takes its shape from each state it reads, and steers what the decoder produces.
