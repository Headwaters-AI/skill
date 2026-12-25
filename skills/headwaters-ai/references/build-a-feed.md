# Build a feed: a source hwai does not read yet

When the person wants a feed hwai does not carry (WeChat, Telegram, a chat app's export, a journal folder), build it as a **feed helper**: a program named `hwai-feed-<id>` in `~/.headwaters/feeds`. hwai finds it by its name and uses it like any built-in feed: `hwai feed:list` shows it, and connect, pull, search and send work on it. Nothing is released and nothing is sent to Headwaters to add it. It stays on this machine.

Check `hwai feed:list` first: if the feed is there, use it (`references/feeds.md`). A helper with a built-in feed's id is ignored.

## 1. Find where the messages are

Ask the person, and look. In order of preference:

- **A local database or files the app keeps** (as Messages and Signal do): fresh on every pull, no export step. Say plainly what permission it needs (Full Disk Access, a Keychain prompt) and ask before reading anything.
- **An export the person makes** (WhatsApp's Export chat, Telegram Desktop's Export chat history): walk them through it, have them save it to one folder, and read the newest export there.
- **An official API with a sign-in**: only when the service offers one for a person's own account. Keep its token in `~/.headwaters/<id>.json`, mode 0600, and never print it.

Read a sample yourself and tell the person what you found (how many conversations, the date range, how speakers are named) before writing the helper. Never copy their messages anywhere else.

## 2. Write the helper

Start from the complete example, which reads a JSON Lines file:

```sh
mkdir -p ~/.headwaters/feeds
curl -fsSL https://raw.githubusercontent.com/Headwaters-AI/cli/main/examples/feed-helper/hwai-feed-jsonl -o ~/.headwaters/feeds/hwai-feed-<id>
chmod +x ~/.headwaters/feeds/hwai-feed-<id>
```

Then change how it reads. Any language works if the file runs on its own (a `#!` line, executable). The id is lower case letters, digits and hyphens.

hwai runs it with one verb as its argument and a JSON request on stdin, and reads one JSON answer from stdout. Write progress or a sign-in link to stderr; the person sees it.

| verb | request | answer |
| --- | --- | --- |
| `describe` | `{}` | `{"title", "from", "medium", "can": [...], "problem"?}` |
| `read` | `{"self", "cursor", "since"?, "exclude", "limit"?}` | `{"chunks": [...], "next": {"imported_through"}, "counts": {"read", "mine"}}` |
| `search` | `{"query": {"words", "since"?, "until"?, "from"?, "limit"}, "self"}` | `{"hits": [...]}` |
| `sign-in`, `sign-out` | `{"write"}`, `{}` | `{}` |
| `send` | `{"to"?, "body", "subject"?, "thread"?}` | `{"id"}` |

`can` lists what it does beyond describing: `read` always, then any of `search`, `sign-in`, `send`, `draft`. The CLI README's Feed helpers section has every field.

Get these right, because a pull depends on them:

- **describe is fast** (under 10 seconds: it runs whenever feeds are listed) and puts what is missing in `problem` ("No export in ~/Downloads/WhatsApp"), so `feed:list` says why it cannot read.
- **read returns only what is new**: messages after `cursor.imported_through` and not before `since`, oldest first, at most `limit`, and `next.imported_through` is the last one returned. Leave out conversations named in `exclude`.
- **One chunk per conversation and month**, its key starting `<id>:` and stable across pulls (`whatsapp:<chat>:2026-12`), so a later pull adds to the same thread instead of making another.
- **Each message** has a stable `id`, an ISO `at`, `self` true for the person's own, `who` the sender's name (the request's `self` for theirs; a name from Contacts, `hwai feed:contacts "<number>"`, over a bare number), and its `text` without signatures or quoted replies.
- **medium** is one of `hwai media:list` (`chat` for messages).
- **A failure** exits non-zero with `{"error": "<what went wrong, in a line>"}` on stdout.

Only add `send` when the person asks for it, and it starts in read mode like every feed.

## 3. Test it before connecting

```sh
hwai feed:list                                  # the feed, with no problem
echo '{"self":"Me","cursor":{},"exclude":[],"limit":20}' | ~/.headwaters/feeds/hwai-feed-<id> read
hwai feed:search <id> "<a word you know is there>"
hwai feed:connect <id> --face me
hwai feed:pull <id> --face me --stock           # counts only: who, how much, what span; nothing sent
```

Read what `read` returned: real names, the person's own messages marked `self`, no duplicated messages, and dates in the right order. Run `read` again with the `next` it returned as `cursor`: it should return nothing new. Show the person the stock counts before the first real pull.
