# Natural language signal processor

An autonomous circuit of three stages, each steered by one face: choices splits one input into the options worth weighing, a decision model selects one with a probability for each, and chat turns the selection into words. Full page, with a tested example in an agent framework: https://docs.headwaters.ai/cookbook/nlsp

## Wiring

- **Options:** `POST /v1/choices` with `model` `@owner~face:maestro-1/choices`, the input as prose in `state`, the question in `instructions`. SDK: `maestro.choices(face=..., state=<text>, question=...)`.
- **Selection:** `POST /v1/decisions` with the options as one choice question. SDK: `maestro.decide(face=..., input=<text>, question=..., options=<the options' names>)`. Read `answers[0].choice` and its probabilities.
- **Words:** a common chat completions client library with `base_url` `https://api.headwaters.ai/v1` and `model` `@owner~face:maestro-1/<chat model>`.

Request shapes change: read the **api** skill and the live docs before you write the code.

## Patterns

- **Fan out** the same input to faces that sit far apart and compare their selections; automate only where they agree.
- **Gate on the probability.** Route a low one (under 0.6 on the top option, or a yes or no between 0.3 and 0.7) to a person.
- **Feed back through a causal state.** Write each decision back as a premise and read `GET /v1/states/{state_id}/items?format=context` for the next pass. Text sent to a stage names a premise as `[[key]]`.
- **Swap a stage** without touching the rest: each takes text and returns text or numbers.
