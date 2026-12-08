# Building with the API

Use the HTTP API for any language, or `hwai` for scripts and probing. The chat endpoints are drop-in replacements for OpenAI's and Anthropic's, so an existing client changes only its `model`: `@owner~face:maestro-1/<chat model>`.

**The live docs are the source of truth** for request syntax, limits, prices and current behaviour. Read the relevant pages as part of the task:

- Documentation index: `https://docs.headwaters.ai/llms.txt`. Append `.md` to a page path for Markdown.
- OpenAPI spec: `https://api.headwaters.ai/openapi.json`. The API base is `https://api.headwaters.ai/v1`, and every call sends the key as `Authorization: Bearer <key>`.
- Prices and limits: `GET /v1/rates`. Models: `GET /v1/models`.

**States** are at `/v1/states`: create, read, close, and `PATCH /v1/states/{id}` to set a `name` (up to 128 characters) and `description` (up to 1024). `GET /v1/states` lists them, and `GET /v1/states?q=<words>` finds them by name or description. A state's tree is its items: `POST /v1/states/{state_id}/items` adds one or a batch, `PATCH` and `DELETE /v1/states/{state_id}/items/{key}` change one premise, and `GET .../items` reads it (`format=context` is the state written for a model). `GET .../history` is every write in order. Chat, choices and decisions never read a state: send its text as the state.

**`POST /v1/choices`** takes `model` (`@owner~face:maestro-1/choices`), the state as text in `state`, the question in `instructions` (leave it out and the face proposes the question it would ask), and an optional `max_choices`. It returns one or more options; a face may propose only one. Send no other fields: `question`, for one, is refused with `422`.

**A decision with a face** takes at most 10 questions per request; split more across requests.

If you can't reach the docs at all, say so and leave out version-dependent details rather than guessing them.

## Errors

Errors return JSON with a `detail` you can show as it stands.

- `422`: the request has the wrong shape, or a field it does not take. The message shows the right form.
- `402`: a paid call was refused; read `detail` for which. A new account with no credit gets it on every paid call: add credit. A key over its own budget gets it too, and there adding credit does not lift it: raise the cap with `hwai key:edit <id> --budget <usd>`. Free state reads and writes still work.
- `409`: choices and decisions on a face with nothing compiled yet (chat still replies from the name and description only), or a face that is busy.
- `429`: a limit was hit. The message says when it resets.
- `503`: retry after `Retry-After`.
- A long call may return `200` with an `error` body if it fails after it started. Treat that as a failure.
