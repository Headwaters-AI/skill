---
name: api
description: >
  Write code against the Headwaters HTTP API: chat endpoints that take existing client libraries
  with a face in the `model` string, `/v1/choices`, `/v1/decisions`, and causal states at
  `/v1/states`. Use when writing or reviewing a program, script, agent framework node or SDK call
  that reaches `api.headwaters.ai`, when a model string such as `@owner~face:maestro-1/<model>`
  appears in code, or when an HTTP error from the API needs explaining.
---
# API

**Reads:** the live docs. **Writes:** your code. Use `hwai` to probe a call before you write it.

The live docs are the source of truth for request shapes, limits and prices. Read the page you need as part of the task:

- Index: `https://docs.headwaters.ai/llms.txt` (add `.md` to a page path for Markdown).
- OpenAPI: `https://api.headwaters.ai/openapi.json`. Base: `https://api.headwaters.ai/v1`. Every call sends `Authorization: Bearer <key>`; read the key from the environment (`HEADWATERS_API_KEY`), never from source.
- Prices and limits: `GET /v1/rates`. Models: `GET /v1/models`.

If you cannot reach the docs, say so and leave out details that depend on the version.

## The calls

- **Chat.** The chat endpoints accept the common chat client libraries unchanged except for `model`: `@owner~face:maestro-1/<chat model>`. Every face is written with its owner.
- **`POST /v1/choices`** takes `model` (`@owner~face:maestro-1/choices`), the prose in `state`, the question in `instructions` (leave it out and the face proposes the question it would ask), and an optional `max_choices`. Send no other fields: `question`, for one, is refused with 422.
- **`POST /v1/decisions`** takes the prose in `input` and typed questions; a yes or no is `predicate` there. `POST /v1/systemone` takes the same in the System One shape, where a yes or no is `noul`. With a face, at most 10 questions a request: split more across requests.
- **Causal states** are at `/v1/states`: create, read, list, rename, close. `PATCH /v1/states/{id}` sets a `name` (up to 128 characters) and a `description` (up to 1,024); `GET /v1/states?q=<words>` finds one by them. A causal state's premises are its items: `POST /v1/states/{id}/items` adds one or a batch, `PATCH` and `DELETE /v1/states/{id}/items/{key}` change or remove one, `GET /v1/states/{id}/items` reads them (`format=context` is the text written for a model).
- **The face in `model`** is always written with its owner. A composite (`(@a~x | @b~y)`), a whole account (`@owner`) and the faceless default (`@seed`) are in the **groups** skill. When you do not know whose a face is, ask, and put the question where the account owner will see it, not only in a code comment.
- Our own request fields are not understood by other APIs. If your code forwards a request body elsewhere, remove them first.

## Errors

Errors are JSON with a `detail` you can show as it stands. 401: no or wrong key. 402: a paid call refused (no credit, or a key over its cap). 404: not found or not yours. 409: a face with nothing compiled, or busy. 422: wrong shape or an unknown field; the message gives the right form. 429: a limit, with when it resets. 503: retry after `Retry-After`. **A long call can answer 200 with an `error` body: treat that as a failure.**

## After the next deploy

> **Not live yet.** Check the OpenAPI document for `causal_state` before you write code that sends it.

```json
"causal_state": {"id": "fs_...", "graph": true, "log": true,
                 "query": "<text>", "keys": ["<key>"], "synopsis": true}
```

- Accepted on the chat endpoints, `/v1/choices` and `/v1/decisions`, with a face. **`id` and at least one part are required; there is no default.** `id` alone, or every part `false`, is a 422. The retired `state_id` and `state_query` are a 422 that names `causal_state`.
- It sits beside own input (`messages`, `input`, `state`) and never replaces it. On chat send only the new messages.
- The response carries a `Headwaters-Causal-State` header and a `causal_state` block: `premises`, `log_items`, `log_dropped`, `tokens`, and `written` (the ids of what the call wrote into the log). Log what was sent; do not assume the whole log fit.
- 413: the graph parts asked for do not fit. Ask for `keys` or `query` instead of `graph`. Nothing is written on an error.
- `GET /v1/states/{id}` takes the same parts as query parameters (`graph`, `log`, `query`, `keys`, `synopsis`), plus `at=<item id>` and `format=input` for the exact text a model would read. Call that dry read in your tests and assert that what you meant to send is in it.
- Premises gain `kind`, `needs`, `reads` and `context`; status is `open`, `verified` or `refuted`; a write answers with `was` and `reopened`. Keys appear as `[[key]]` in text a model reads, and a key holding `[[` or `]]` is refused.
- What a face said, proposed or decided carries a `why_` id. Store the id; the cause behind it is never returned as code.

Full model: the **state** skill's `references/AFTER-DEPLOY.md`.

For a three-stage pipeline (options, then a ranking, then words), see the **cascade** skill and its `references/nlsp.md`.

**Next:** **setup** for keys and cost; **state** for the model behind `/v1/states`.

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
