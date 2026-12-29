# Writing to someone for the person

When work on the person's goals needs a message sent (an email, a text, a reply in a thread), draft or send it through their own feeds, as each feed's mode allows.

A feed's mode says what you may do with it, and only the person sets it (`feeds.md`):

```sh
hwai feed:list --json        # each feed's "mode" (read, drafts or full) and the modes it can take
```

- **read:** you may not write through it. Tell the person what you would send, and on which feed.
- **drafts:** you write a draft; the person sends it. This is the usual case.
- **full:** you send. It is meant for an account of the agent's own, so write as that assistant, not as the person.

Never change a mode and never send a draft yourself: an app that refuses either from an agent (3rdI does) is the person's safeguard, and a way around it breaks their trust.

A connector feed (`connector:claude_ai_Gmail`) has a trust instead of a mode, shown as `trust` in `hwai feed:status --json`: `none` means read, `some` means drafts, `full` means full. You draft and send with the connector's own tools, within that trust.

## 1. Find the thread

Answer on the channel the conversation already lives on. Find it in the person's own messages:

```sh
hwai feed:search mail "<words>" --from "<them>" --json    # or imessage, outlook; for a connector, its own search
```

Each hit names its conversation (`conversation.id`). Reply into it with `--thread <id>`: a reply needs no `--to` or `--subject`, they come from the thread. Write to someone new with `--to` (an address; for Messages a number, or a name in their Contacts). Not sure who someone is, or which address to use? `hwai feed:contacts "<name, number or address>" --json`. Never guess between two people with the same name.

## 2. Write it as the person

Read how they write to this person (the thread you found, and their own face) and match it: greeting, length, language and sign-off. Say only what the work needs and what you know is true. Never promise anything for them that they have not agreed to.

## 3. Draft or send

```sh
hwai feed:send <feed> --thread <id> --body-file reply.txt --json
hwai feed:send mail --to sam@example.com --subject "Friday" --body "..." --json
```

Apple Mail holds several addresses. A reply goes from the one of theirs the conversation used. For a new message, choose with `--from <one of their addresses>` when it matters which one it comes from (a shared inbox, a work address). The reply's `from` says which it is.

In drafts mode the reply holds `draft`, a pointer (`gmail-draft:<id>`, `outlook-draft:<id>`, or `outbox://<machine>/<id>` for a draft kept on this machine). The text itself never goes to Headwaters: never copy it into a state. `hwai feed:outbox` lists the drafts kept on this machine.

Through a connector, make the draft with its own tool (Gmail's `create_draft`, with `replyToMessageId` for a reply). Its pointer is `connector:<server>-draft:<the draft's id>`.

## 4. Put the pointer on the premise

The premise is the step of a goal this message serves: add it under that goal (`--and "<goal>"`) when it is not there yet. It waits on the person, with the pointer as its value:

```sh
hwai state:edit "<key>" --state-id <fs_...> --author <your name> --value '{"draft":"<pointer>"}' --await authority --note "Drafted a reply to <who> on <feed>."
```

The person sends it (in 3rdI, SEND, on Home or on that premise), and the premise is verified. In full mode, once it is sent, give the premise back for their review with what you sent, to whom and when as its value.
