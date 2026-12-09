# Cookbook: natural language signal processor

An autonomous circuit of three parts, each steered by one face: choices is the demultiplexer (one state in, the options out), a decision model is the multiplexer (the options in, one selected with a probability for each), and chat is the modulator (the decision in, words out). Full page, with a tested LangGraph example: https://docs.headwaters.ai/cookbook/nlsp

## Wiring

- Demultiplexer: `POST /v1/choices` (SDK `maestro.choices(face=..., state=<text>, question=...)`).
- Multiplexer: `POST /v1/decisions` with the options as one choice question (SDK `maestro.decide(face=..., input=<text>, question=..., options=<the choices' options>)`); read `answers[0].choice` and its probabilities.
- Modulator: any OpenAI-compatible client with `base_url` `https://api.headwaters.ai/v1` and `model` `@owner~face:maestro-1/<chat model>`; in LangChain, `ChatOpenAI(base_url=..., model=...)`.

## Patterns

- Fan out to several faces and compare their selections; automate only where they agree.
- Gate on the decision's probability; route low ones to a person.
- Feed back through a causal state: name it in `causal_state` on each HTTP call, with the parts to read, and each call's output is written into it for the next pass (the SDKs do not send `causal_state` yet).
- Any stage takes text and returns text or numbers, so it can be swapped without touching the rest.
