---
name: groups
description: >
  Use several faces together: keep a named group of faces (`hwai group:*`), run a panel that
  asks each face the same question and compares, or combine faces into one with set operators
  such as `(@a~x | @b~y)`, a whole account (`@owner`), or the seed faces. Use when someone wants
  an advisory panel, a review board, a debate, a focus group, faces organised by project or
  client, a composite face, or asks what `@owner` alone or a call with no face means.
---
# Groups

There are three ways to use faces together, and they answer different needs:

| Need | Use |
|---|---|
| Keep a set of faces by project, client or team, and find them again | a **group** |
| Hear each view apart and compare them | a **panel**: the same call to each face |
| One judgement that draws on several faces at once | a **composite** in the model string |

**Reads:** `hwai group:list`, `hwai group:members`. **Writes:** groups and their members. Groups are free; every call to a face is paid.

## A group

```bash
hwai group:create --name "<name>" --description "<what the group is for>" --protocol-file protocol.md
hwai group:add <group id> --face @owner~alias --face @seed~<role>
hwai group:members <group id>
hwai face:list --group <group id>                   # its faces, as a list to work from
hwai group:list
hwai group:edit <group id> --protocol-file protocol.md
hwai group:remove <group id> @owner~alias
```

- A group holds any face this account can reach: its own, published ones, and ones shared with it. Write each with its owner.
- `--protocol` (at most 1,000 words, markdown or a diagram) says how the faces work together: who proposes, who ranks, who has the last word. Write it before a panel runs, so the next session runs it the same way.
- A member whose owner unpublishes or stops sharing it is kept and marked unreachable; say so instead of dropping it silently.
- `hwai face:groups <alias> --group <id>` **replaces** all of a face's memberships. Use `group:add` to add one. `group:delete` removes the group, never the faces: ask the account owner first.

## A panel

```bash
for f in @owner~auditor @owner~growth-lead @owner~designer; do
  hwai maestro:choices --face "$f" --state "<what is the case>" --question "<the fork>" --json
done
hwai maestro:decide --face @owner~<a face that proposed none of them> --state "<what is the case>" \
  --question "<the fork>" --option a="<pooled option>" --option b="<pooled option>"
```

- Pick faces for their distance from each other, not only their fit: the value is in the options one view would not find.
- Keep which face proposed which option. Rank the pool under a face that proposed none of it, or under each and compare, so no view grades its own ideas.
- Where the faces agree, act; where they split, the choice usually belongs to an authority. Ask, and record their answer with `--said` (the **state** skill).

## A composite

```
(@owner~a | @owner~b):maestro-1/<decoder>        union
(@owner~a & @owner~b)                             intersection
(@owner~a - @owner~b)                             difference
(@owner~a ^ @owner~b)                             symmetric difference
@owner:maestro-1/<decoder>                        every face of that account you may use
```

- Pass a composite anywhere a face goes: `--face "(@owner~a | @owner~b)"`. Parentheses nest; another account's readable face mixes with yours.
- **A composite has no name.** No operand's name or personal facts speak for it: only how the faces judge and write combines. Do not tell a reader it is any one of them.
- `hwai face:create --name "<label>" --alias <alias> --formula "a | b"` saves one over your own faces, by bare alias.
- **No face at all** runs as `@seed`, every published role face together, and the seed faces change over time. Name a face when you need the same judgement each time.
- **Too much to combine** is refused with 422 asking you to select fewer faces: name the ones you want. A single face is never refused for size. A key limited to some faces must allow every face a composite uses, or the call answers 403.

**Next:** **choices** and **decide** for each call of a panel; **faces** to find or make members; **cascade** for the model string.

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
