# Feeds: the person's own writing, kept current

A feed reads what the person writes where they already write it, on their own machine, and keeps their face and its state current. What a feed reads stays on the machine until a pull sorts it: the writing worth learning from goes to the face, and what it says about their goals goes to the state's log as evidence.

| feed | reads | can write |
| --- | --- | --- |
| `imessage` | Messages on this Mac (iMessage and SMS) | yes |
| `mail` | Apple Mail on this Mac | yes |
| `connector:claude_ai_Gmail` | Gmail, through the connector in the person's agent app | yes, through the connector |
| `connector:claude_ai_Google_Calendar` | Google Calendar, the same way, up to a year ahead | no |
| `github:<owner>/<repo>` | a repository's issues and pull requests, with their `gh` sign-in | no |
| `outlook` | Outlook.com, Hotmail or Microsoft 365 mail, through a Microsoft sign-in | yes |
| `signal` | Signal for Mac, linked to the phone with its history; needs `brew install sqlcipher` | no |
| `whatsapp` | WhatsApp for Mac, or chats exported from the phone | no |
| `telegram` | chats exported from Telegram Desktop as JSON | no |
| `calendar` | the events in Calendar on this Mac, a year back and a year ahead | no |
| `notes` | Apple Notes on this Mac | no |
| `sessions` | the person's own coding-agent sessions | no |
| `files` | folders and files on this machine the person chooses: text, Markdown, Word, RTF, HTML, OpenDocument (PDF with `pdftotext`) | no |

The Mac feeds need Full Disk Access for the app that runs `hwai`. `hwai feed:list` says which feeds this machine can read, and why not.

## Setting a feed up

When `hwai feed:list` gives a feed a problem, walk the person through it, one step at a time, and run `hwai feed:list` again after each:

- **Full Disk Access** (Messages, Mail, Notes, Calendar, WhatsApp for Mac): System Settings > Privacy & Security > Full Disk Access, add the app that runs `hwai` (the terminal, or the desktop app), then reopen it.
- **WhatsApp:** best is WhatsApp for Mac from the App Store, linked to the phone (open it, scan the code with the phone): it is read fresh on every pull. Without it, the person exports each chat from the phone (open the chat, More > Export chat, Without media) and saves the files in `~/.headwaters/feeds/whatsapp`. With only one exported chat, hwai cannot tell which sender is the person: ask their name as WhatsApp shows it and write `{"me": "<that name>"}` to `~/.headwaters/feeds/whatsapp.json`.
- **Telegram:** Telegram keeps its data encrypted, so the person exports it from Telegram Desktop (telegram.org/apps): Settings > Advanced > Export Telegram data, with Personal chats (and Private groups if they want them) and the format Machine-readable JSON, saved in `~/.headwaters/feeds/telegram`. A new export later adds what is new.
- **Signal:** Signal for Mac, linked to the phone with its message history, and `brew install sqlcipher`. Connecting asks macOS once for Signal's key: the person chooses Allow.
- **Gmail, Google Calendar:** the person adds the connector in their agent app (in Claude Code, `/mcp`) and signs in there; see Connectors below. The older `gmail` feed, with a browser sign-in of its own, goes on working where it is connected.
- **Outlook:** nothing to install; connecting opens a sign-in in the browser.
- **Apple Mail with several accounts:** `hwai feed:accounts mail` lists them. Before the first pull, ask which ones to read, then `hwai feed:connect mail --account <address>` (repeatable); `--add` and `--remove` change it later. An account that writes from several addresses lists each under it (hwai 0.3.39): `--remove support@example.com` leaves out one of them, and the conversations sent to or written from it, unless the person wrote in them from another. An account or address left out is out of the syncs and of `feed:search`: never read it another way. `--forget <account>` deletes what it had brought in, for good: only when the person asks for exactly that.
- **Calendars:** the same command chooses them (hwai 0.3.38): `hwai feed:accounts calendar`, or `hwai feed:accounts connector:claude_ai_Google_Calendar`. For Google Calendar the first reply is the calls to make on the connector: make them and ask again with `--given`, as for a pull. Connect it first, then leave out what the person does not want with `--remove`, before the first pull.
- **Files:** ask which folders hold the person's own writing and plans, then `hwai feed:connect files --path <folder>` (repeatable); `hwai feed:paths files --add <folder>` or `--remove <folder>` changes the list later. Skip folders of other people's documents, downloads and code: what Files reads becomes the person's own words. Only text is read, a file that did not change is never read again, and a changed one sends only its new paragraphs.

For a source not in the table, see `build-a-feed.md`.

## Connect and sync

```sh
hwai feed:list --json                          # every feed, whether it is connected, its mode
hwai feed:connect outlook --face me            # signs in where the feed needs it; the first pull reads 365 days back
hwai feed:connect imessage --exclude "<a contact or chat to leave out>"
hwai feed:pull --all --face me                 # read what is new and sort it
hwai feed:status --face me --json              # the last pull, when the next is due, and what failed
hwai feed:disconnect outlook --face me         # stops reading and forgets the sign-in on this machine
```

A pull reads only what is new since the last one. `--window` sets how far back the first pull reads (365 days by default). `hwai feed:pull --plan` prints the sorting work as JSON so your own model can do it, and `--apply` finishes it with your answers. `--unattended` is for a schedule: it never bills credits.

## Connectors

Any MCP server or plugin in the person's agent app can be a feed: `hwai feed:connect connector:<server>`. In 3rdI, ADD FEED connects it and 3rdI does the syncing. Elsewhere hwai holds no sign-in to it, so you make the calls:

1. `hwai feed:pull connector:<server> --plan --given - --json`, with `[]` on stdin.
2. When it answers `{"calls": [{"tool", "args"}]}`, make each call on that connector, then run step 1 again with every answer so far: `[{"tool", "args", "result"}]`. The calls only read.
3. Once it answers with batches, sort them as for any feed, and give the same list to `--apply` as `given`. Keep none of it in a file.

hwai reads Gmail and Google Calendar this way. Read any other connector yourself, for what bears on the person's plans, and record it with `hwai feed:mark`.

`hwai feed:search` covers only the feeds hwai reads itself. To search a connector, use its own search.

## Modes: what agents may do with a feed

Each feed that can write has a mode, kept on this machine and set only by the person:

- **read** (the default): agents may read it, never write through it.
- **drafts**: agents write drafts; the person sends them.
- **full**: agents send. Meant for an account that belongs to the agent, not the person's own.

`hwai feed:mode <feed>` shows a feed's mode. Changing it, and sending a draft (`hwai feed:release`), are the person's alone: never do either yourself, and never look for a way around an app that refuses them. Gmail and Outlook sign in again in the browser when the person moves between reading and writing. Writing for the person is in `write-for-someone.md`.

Each folder of `files` has its own mode (`--path <folder>`): in **drafts** an agent writes its version as a new file beside the original for the person to adopt, never changing the original; in **full** it may edit the file. In **read** it writes nothing in that folder. An agent never deletes a file and never runs one it found there.

Each feed, and each folder, also has a **goals** setting, kept the same way and set only by the person: what agents may do to the person's goals with what it shows. `ask` proposes every change, `settle` settles a step the person's own act shows and proposes the rest, `edit` writes what it finds; files default to `ask`, other feeds to `settle`. `hwai feed:goals <feed> [--path <folder>]` shows it; changing it is the person's alone. How the goal step follows it is in `goals-from-feeds.md`.

The person sets both at once as a feed's **trust** (`hwai feed:trust <feed> [--path <folder>]` shows it): `none` is read and ask, `some` is drafts and settle, `full` is full and edit, and it reads back as the lower of the two. Changing it is the person's alone, like the mode.

`hwai feed:every <feed> <time>` sets how often a connected feed is synced (4 hours unless the person chose otherwise, `hwai account:preferences feed_sync_seconds`). Set it only when the person asks.

## Search and contacts

```sh
hwai feed:search mail "<words>" --from "<them>" --json         # the person's own messages, on this machine
hwai feed:contacts "<name, number or address>" --json           # who someone is, from the Contacts on this Mac
```

Search reads the feed itself, not only what reached the face, so it finds what a pull left out. Contacts tells apart two people with the same first name: never guess between them.

## From feeds to goals

Each pull writes what it found to the face state's log and reopens the premise "the state reflects the feeds". Working that evidence into goals is in `goals-from-feeds.md`.
