# k10 · LLM extraction (90 min)

The model is the one unreliable station on the line. Your code decides what counts as a good answer, and what happens when the answer is bad.

## The task

In `extract.py`, `build_prompt(text)` is already written. Write `extract_invoice(text, client)`:

1. Send `build_prompt(text)` with `client.complete(prompt)`. It returns the model's reply as a string.
2. Parse the reply as JSON. Models often wrap JSON in a Markdown fence (a line with ```` ```json ```` before it and ```` ``` ```` after it), so strip that first.
3. The result must be a JSON **object** containing all of `REQUIRED_KEYS`.
4. If parsing fails or keys are missing, ask again: send the original prompt followed by a short message that says what was wrong. The message must name the missing keys, or say the JSON was invalid. Use `RETRY_TEMPLATE`.
5. At most **3 calls in total**. After the third bad reply, raise `ExtractionError`.
6. Return the parsed dict.

`client` is anything with a `complete(prompt) -> str` method. The tests use a fake client, so you don't need an API key.

## Try it for real (optional, after the tests pass)

Write a small class `ClaudeClient` with a `complete` method that calls the Anthropic API with the official `anthropic` Python SDK, then run `extract_invoice` on one of the gate's sample documents. Keep your API key in an environment variable, never in code. This part has no tests and is yours to write.

- https://docs.anthropic.com/en/api/client-sdks

## Concepts

`json.loads`, `json.JSONDecodeError`, `typing.Protocol`, retry loops with a limit, building error messages, custom exceptions.

## Docs

- https://docs.python.org/3/library/json.html
- https://docs.python.org/3/library/typing.html#typing.Protocol
