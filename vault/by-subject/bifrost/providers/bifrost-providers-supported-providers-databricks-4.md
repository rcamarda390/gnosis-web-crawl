---
title: "Databricks: Reasoning on Claude endpoints"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Databricks: Reasoning on Claude endpoints."
relates_to: ["bifrost-providers-supported-providers-databricks", "bifrost-providers-supported-providers-databricks-3", "bifrost-providers-supported-providers-databricks-5"]
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Databricks: Reasoning on Claude endpoints.

## Reasoning on Claude endpoints

Claude endpoints on Databricks reject `reasoning_effort` and take Anthropic's `thinking` object instead. Bifrost translates for you: a reasoning budget (`reasoning.max_tokens`) is sent as `budget_tokens`, an effort label is scaled to a budget the same way the Anthropic provider does, and models that only offer adaptive thinking get `{"type": "adaptive"}`. `max_completion_tokens` is raised above the budget when you have not set one, because the endpoint requires the ceiling to exceed the budget.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "databricks/databricks-claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "What is 17 * 23?"}],
    "reasoning": {"effort": "high", "max_tokens": 2048}
  }'
```

Every Databricks endpoint, Claude or not, returns reasoning as a content block (`{"type": "reasoning", "summary": [...]}`). Bifrost lifts it onto `reasoning` and `reasoning_details` (with the signature) on the message and on each streaming delta, so clients read it the same way as from any other provider.

To speak the Databricks dialect directly, send `thinking` as a top-level field; Bifrost passes it through untouched and does not add its own.

## Image inputs

Claude endpoints on Databricks accept only inline image data (`Http data URLs are not supported by Claude`). Bifrost fetches any `http(s)` `image_url` and sends it as a base64 data URL. The fetch uses the same SSRF-safe downloader as the Bedrock and Anthropic providers: only `http`/`https`, no private or loopback addresses, 25 MiB cap. A URL that cannot be fetched fails the request with a 400 rather than sending the model a request with the image silently removed.

## Provider-specific parameters

Databricks accepts fields Bifrost does not model canonically, such as `service_tier` for priority pay-per-token inference. Send them as top-level fields and Bifrost forwards them:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "databricks/databricks-claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "Hello!"}],
    "service_tier": "priority"
  }'
```

## Parameter support per model

Bifrost's parameter set is wider than any single Databricks endpoint accepts, and both surfaces answer an unknown field with a 400 rather than ignoring it. Each optional parameter is therefore checked against the Bifrost datasheet record for the model behind the endpoint before the request goes out:

| Parameter | Dropped when the datasheet says |
| - | - |
| `reasoning_effort` | the model does not take an effort label |
| `temperature`, `top_p`, `top_k` | `supports_sampling_params: false` — the adaptive-thinking Claude endpoints reject them |
| `tool_choice` | `supports_tool_choice: false` |
| `parallel_tool_calls` | `supports_parallel_function_calling: false` |
| `response_format` (`text.format` on Responses) | `supports_response_schema: false` |
| `stop`, `presence_penalty`, `frequency_penalty` | the field is listed in `unsupported_fields` |

A model the datasheet does not describe keeps every field except `reasoning_effort` and `parallel_tool_calls` — Databricks endpoint names are workspace-defined, so there is nothing to identify an unknown endpoint by, and a silent drop is worse than an upstream error you can read. `parallel_tool_calls` is the exception because both surfaces reject it outright; it is only sent when the datasheet row opts in.

`reasoning_effort` resolves through `unsupported_fields` → `supports_reasoning_effort` (or a published effort ladder) → a `reasoning_effort` entry in the row's parameters → the model reasons and is not Claude-family. Claude endpoints on Databricks reason through a thinking budget and reject an effort label, so it is translated to `thinking` there (see [Reasoning on Claude endpoints](#reasoning-on-claude-endpoints)). A requested effort is clamped onto the levels the model publishes.
