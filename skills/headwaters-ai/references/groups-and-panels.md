# Groups, panels and composites: faces together

Three ways to use faces together, for different needs:

| Need | Use |
|---|---|
| Keep a set of faces by project or client, and find them again | a **collection** (a group) |
| Work with other people: share faces with them and keep goals together | a **team** (a group) |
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

## A team

```sh
hwai group:create --name "<name>" --kind team
hwai group:add <team id> --face @me~<your face>          # shared with everyone on the team
hwai group:invite <team id> <username>                  # invites that account
hwai group:invite <team id> <email>                     # emails a one-time code
hwai group:join <code>                                  # takes an emailed invite
hwai group:invite <team id> --list                      # open invites (--cancel <id> withdraws)
hwai state:create --team <team id> --name "<the work>"    # a state the team writes
hwai group:admin <team id> <username>                   # another admin (--remove: a member again)
hwai group:edit <team id> --manager <username>            # hand your own admin role over
```

- A group's kind is set when it is made and never changes. A collection shares nothing.
- A face is shared with the team only when **its owner** put it there. An invited account joins by adding a face of its own; `group:list` shows the teams it is invited to, and `group:invite <team id> --cancel <id>` declines. An email invite sends a code, which works once, with an account made with any email; an address is emailed at most once per team in 10 days, and if the email does not arrive, it may be in spam.
- Members write the team's states; its admins own them. A team can have several admins, each of whom can invite, edit and delete it; the last admin cannot be removed. A state belongs to a face or a team, never both.
- A team that still owns states cannot be deleted: take each one back (`state:rename --team ""`) or close it first.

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
