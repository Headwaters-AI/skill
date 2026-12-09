# Building with the API

Use the HTTP API for any language, or `hwai` for scripts and probing. The chat endpoints are drop-in replacements for OpenAI's and Anthropic's, so an existing client changes only its `model`: `@owner~face:maestro-1/<chat model>`.

**The live docs are the source of truth** for request syntax, limits, prices and current behaviour. Read the relevant pages as part of the task:

- Documentation index: `https://docs.headwaters.ai/llms.txt`. Append `.md` to a page path for Markdown.
- OpenAPI spec: `https://api.headwaters.ai/openapi.json`. The API base is `https://api.headwaters.ai/v1`, and every call sends the key as `Authorization: Bearer <key>`.
- Prices and limits: `GET /v1/rates`. Models: `GET /v1/models`.

**States** are at `/v1/states`: create, read, close, and `PATCH /v1/states/{id}` to set a `name` (up to 128 characters) and `description` (up to 1024). `GET /v1/states` lists them, and `GET /v1/states?q=<words>` finds them by name or description. A state's writes are its items: `POST /v1/states/{state_id}/items` adds one or a batch, `PATCH` and `DELETE /v1/states/{state_id}/items/{key}` change one premise; each write answers with `reading` (the premise now, `was`, and what it `reopened`). `GET /v1/states/{state_id}` reads it by parts: `graph`, `log`, `query`, `keys` (repeatable), `synopsis`, and `at=<log id>` for an earlier point; `format=input` returns the exact text a model would read. `GET .../items` (the outline) and `GET .../history` still answer.

**A model call reads a causal state** when it names one: `causal_state: {id, graph, log, query, keys, synopsis}` on `/v1/choices`, `/v1/decisions`, `/v1/systemone`, `/v1/chat/completions`, `/v1/responses` and `/v1/messages`. Name at least one part: `id` alone is a `422`. The call's own input is never cut; the graph parts go in whole or the call is a `413` (nothing sent, written or charged; the body's `fits` says what would); the log fills what is left, newest first. The answer carries a `Headwaters-Causal-State` header (`premises`, `log_items`, `log_dropped`), choices and decisions also a `causal_state` body block with the ids `written`, and what the call produced is written into the state's log. On chat, send only the new messages: the log already holds the earlier turns.

**`POST /v1/choices`** takes `model` (`@owner~face:maestro-1/choices`), the state as text in `state` (up to 14,000 tokens, shared with any `causal_state` parts), the question in `instructions` (leave it out and the face proposes the question it would ask), and an optional `max_choices`. It returns one or more options; a face may propose only one. Send no other fields: `question`, for one, is refused with `422`.

**A decision with a face** takes at most 10 questions per request; split more across requests.

If you can't reach the docs at all, say so and leave out version-dependent details rather than guessing them.

## Errors

Errors return JSON with a `detail` you can show as it stands.

- `422`: the request has the wrong shape, or a field it does not take. The message shows the right form.
- `402`: a paid call was refused; read `detail` for which. A new account with no credit gets it on every paid call: add credit. A key over its own budget gets it too, and there adding credit does not lift it: raise the cap with `hwai key:edit <id> --budget <usd>`. Free state reads and writes still work.
- `409`: choices and decisions on a face with nothing compiled yet (chat still replies from the name and description only), or a face that is busy.
- `413`: the `causal_state` parts asked for do not fit beside the call's own input. Ask for `keys` or a `query` instead of `graph`. Nothing was charged.
- `429`: a limit was hit. The message says when it resets, and `Retry-After` gives the seconds. Sign-in, sign-up and password-reset routes have their own limits ("Too many failed sign-ins for this account; try again in 58 seconds.").
- `503`: retry after `Retry-After`.
- A long call may return `200` with an `error` body if it fails after it started. Treat that as a failure.
