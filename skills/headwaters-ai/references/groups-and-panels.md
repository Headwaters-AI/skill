# Groups, panels and composites: faces together

Three ways to use faces together, for different needs:

| Need | Use |
|---|---|
| Keep a set of faces by project, client or team, and find them again | a **group** |
| Hear each view apart and compare them | a **panel**: the same call to each face |
| One judgement that draws on several faces at once | a **composite** in the model string |

Groups are free; every call to a face is paid.

## A group

```sh
hwai group:create --name "<name>" --description "<what it is for>" --protocol-file protocol.md
hwai group:add <group id> --face @owner~alias --face @seed~<role>
hwai group:members <group id>
hwai face:list --group <group id>
hwai group:edit <group id> --protocol-file protocol.md
hwai group:remove <group id> @owner~alias
```

- A group holds any face this account can reach: its own, published ones and ones shared with it. Write each with its owner.
- `--protocol` (at most 1,000 words) says how the faces work together: who proposes, who ranks, who has the last word. Write it before a panel runs, so the next session runs it the same way.
- A member whose owner unpublishes or stops sharing it is kept and marked unreachable: say so rather than drop it silently.
- `hwai face:groups <alias> --group <id>` **replaces** all of a face's memberships; use `group:add` to add one. `group:delete` removes the group, never the faces: ask the account owner first.

## A panel

```sh
for f in @owner~auditor @owner~growth-lead @owner~designer; do
  hwai maestro:choices --face "$f" --state "<what is the case>" --question "<the fork>" --json
done
hwai maestro:decide --face @owner~<a face that proposed none of them> --state "<what is the case>" \
  --question "<the fork>" --option a="<pooled option>" --option b="<pooled option>"
```

- Pick faces for their distance from each other, not only their fit: the value is in the options one view would not find.
- Keep which face proposed which option. Rank the pool under a face that proposed none of it, or under each and compare, so no view grades its own ideas.
- Where the faces agree, act; where they split, the choice usually belongs to an authority. Ask, and record their answer with `--said`.

## A composite

Set operators on faces go anywhere a face goes (`--face "(@owner~a | @owner~b)"`); the forms and their meaning are in `FACES.md`.

- **A composite has no name.** No operand's name or personal facts speak for it: only how the faces judge and write combines. Never tell a reader it is any one of them.
- **Too much to combine** is refused with a 422 asking you to select fewer faces: name the ones you want. A key limited to some faces must allow every face a composite uses, or the call answers 403.
