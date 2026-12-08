# The causal state model after the next deploy

> **Not live in CLI 0.0.10.** Everything here lands with the next deploy and the CLI release that follows it. The gate: `hwai state:add --help` lists `--kind`, and `hwai maestro:choices --help` lists `--causal-state`. If either is missing, use the flags in each skill's main text. Old flags and old words keep working as aliases.

## One object

A causal state is an **event log**: every write, appended in time order, never removed. The **graph** of premises is what you get by replaying the log: the latest reading of each key, and its status. Reading the graph, reading the log and reading the graph as it stood at an earlier item all come from that one log.

## The premise

| Field | Who writes it | What it is |
|---|---|---|
| `key` | you | 1 to 120 characters, one line, naming what the premise is. A key that contains `[[` or `]]` is refused |
| `value` | you | one statement, up to 4,000 characters |
| `kind` | you | `goal`, `condition` (the default), `fact`, `test` |
| `needs` | you | one nested AND/OR expression over other premises of the same causal state. No cycles, never itself |
| `reads` | you | a test only: the premises it checks. Never counts for truth |
| `context` | you | what the premise was written from, by reference: log items by id (a message, a tool result, an option, a choices record, a decision), an authority's words (`said`), or a note |
| `status` | the server | `open`, `verified`, `refuted` |
| `author`, `claimed_by`, times | the server | who wrote the reading in force, who holds a claim, when |
| `complete` | you or refine | whether what is under it is enough. It never affects status |

There are no numbers and no outline positions: a premise is always named by its key.

## Status

| Kind | Verified | Refuted | Otherwise |
|---|---|---|---|
| `fact` | when written: it is stated by an authority | an authority takes it back | |
| `test` | its latest result passed and nothing it reads has changed since | its latest result failed, same condition | open: no result yet, or something it reads changed after the result |
| `goal`, `condition` | an authority says so, or its `needs` hold (AND: all verified; OR: any one) | an authority says so, a test under it fails, or its `needs` fail | open. With no `needs` it stays open until a test or an authority settles it |

An agent cannot verify a condition by saying so. It writes a test and records the result. An authority's verdict outranks `needs`.

A goal whose only operand is a fact stated by an authority reads verified until more is written under it. That is why completeness is checked apart from truth.

## What a change reopens

Changing a premise can make others fall from verified to open: a test that reads it, everything above that test through `needs`, and every decision that rested on it. The answer to the write lists them in `reopened` and gives the earlier value in `was`. A reopened test stays open until it is run again. A reopened decision stays open until it is decided again.

## Writing (the flags that arrive)

```
hwai state:add "<key>" "<value>"
    --kind goal|condition|fact|test
    --needs '"a" & ("b" | "c")'
    --and "<key>" | --or "<key>"
    --reads "<a>,<b>"
    --said "<an authority's words>" | msg_...
    --context <id> ...

hwai state:edit "<key>"
    --value  --key "<new key>"  --kind  --needs  --and|--or  --reads
    --status verified|refuted|open
    --said "<an authority's words>" | msg_...   --context <id> ...   --note "<text>"
    --complete | --no-complete
```

`--status` on a test is its result. `--status` on any other premise is an authority's verdict and needs `--said`.

## Reading by parts

`hwai state:get` takes the same parts a virtual model can be sent:

| Flag | Part |
|---|---|
| `--graph` | every premise in force, once, each with its kind, needs, status and context |
| `--log` | the log, newest first (`--order asc`, `--limit`, `--after`) |
| `--keys "<a>,<b>"` | those premises and what relates to them |
| `--query "<text>"` | the 5 premises closest to the text by meaning, and what relates to them |
| `--synopsis` | each goal, the facts, and what can be worked on now |
| `--at <item id>` | any part as it stood after that log item |
| `--input` | the exact text a model would read for the parts named (`--chat`: the messages a chat call would receive) |

Read `--input` before any paid call that sends a causal state: it is the only way to see what the model will receive.

## Sending a causal state to a virtual model

Every inference call can name a causal state and the parts of it to send, beside its own input:

```json
"causal_state": {"id": "fs_...", "graph": true, "log": true,
                 "query": "<text>", "keys": ["<key>", "<key>"], "synopsis": true}
```

- **`id` and at least one part are required. There is no default.** `id` alone is refused with 422: say which parts to send (graph, log, query, keys or synopsis, in any mix).
- In the CLI: `--causal-state fs_...` with `--graph`, `--log`, `--query "<text>"`, `--keys "<a>,<b>"`, `--synopsis` on `maestro:choices`, `maestro:decide` and `maestro:chat`. Always pass a part flag with it.
- It sits beside own input and never replaces it. On chat, send only the new messages.
- Own input is never cut. The graph parts asked for are sent whole or the call is refused with 413: ask for `keys` or `query` instead of the whole graph. The log is sent newest first, as much as fits.
- What the call produced is written into that causal state's log: the reply, the choices record, or the decision. Premises are never written by inference: you write them and reference what the server wrote by id (`--context opt_...`, `--context dec_...`).
- The answer reports what was sent: `premises`, `log_items`, `log_dropped`, and the ids of what was written.
- It needs a face: a bare model with a causal state is refused with 422. Another account's causal state is a 404.
- Own input on choices rises from 3,000 to 14,000 tokens.

## Keys in text a model reads

A key is written `[[key]]` (double square brackets) wherever it is named in text a model reads: the server's renders, references such as `depends on: [[Venue and dates]]`, and a decision's `chose [[Lake hotel]]`. Write keys the same way in your own prose to a model. A choice that is not a key is quoted instead.

## Causes travel by id

What a face said, proposed or decided carries a `why_` id. A premise has no cause of its own: its causes are its context. When a premise is written from an option or a decision, reference it (`--context opt_...`) and the cause travels with it. No response returns the code behind a cause.

## The log as a model reads it

Each entry starts with its type: `MESSAGE`, `PREMISE` (with a verb: `ADDED`, `CHANGED`, `RENAMED`, `REMOVED`), `CHOICES`, `DECISION`, `TOOL`. A speaker is written with its type: `face @owner~alias`, `agent <name>` or `User`. A role never confers trust: only words marked with `said` read `an authority said`.
