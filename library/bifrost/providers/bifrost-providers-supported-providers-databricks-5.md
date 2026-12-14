---
title: "Databricks: Image inputs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks: Image inputs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-6.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks: Image inputs.

## Image inputs

Claude endpoints on Databricks accept only inline image data (Http data URLs are not supported by Claude). Bifrost fetches any http(s) image_url and sends it as a base64 data URL. The fetch uses the same SSRF-safe downloader as the Bedrock and Anthropic providers: only http/https, no private or loopback addresses, 25 MiB cap. A URL that cannot be fetched fails the request with a 400 rather than sending the model a request with the image silently removed.

## Provider-specific parameters

Databricks accepts fields Bifrost does not model canonically, such as service_tier for priority pay-per-token inference. Send them as top-level fields and Bifrost forwards them:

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
| reasoning_effort | the model does not take an effort label |
| temperature, top_p, top_k | supports_sampling_params: false — the adaptive-thinking Claude endpoints reject them |
| tool_choice | supports_tool_choice: false |
| parallel_tool_calls | supports_parallel_function_calling: false |
| response_format (text.format on Responses) | supports_response_schema: false |
| stop, presence_penalty, frequency_penalty | the field is listed in unsupported_fields |

A model the datasheet does not describe keeps every field except reasoning_effort and parallel_tool_calls — Databricks endpoint names are workspace-defined, so there is nothing to identify an unknown endpoint by, and a silent drop is worse than an upstream error you can read. parallel_tool_calls is the exception because both surfaces reject it outright; it is only sent when the datasheet row opts in.

reasoning_effort resolves through unsupported_fields → supports_reasoning_effort (or a published effort ladder) → a reasoning_effort entry in the row's parameters → the model reasons and is not Claude-family. Claude endpoints on Databricks reason through a thinking budget and reject an effort label, so it is translated to thinking there (see Reasoning on Claude endpoints). A requested effort is clamped onto the levels the model publishes.

Anthropic-native fields — context_management, cache_control, speed, inference_geo, task_budget, container, mcp_servers — are always dropped, whatever the model. Both Databricks surfaces are OpenAI-shaped and reject them even on Claude endpoints.

## Provisioned throughput

A provisioned-throughput endpoint uses the same request format as a pay-per-token one. Address it by its endpoint name on the Model Serving surface — no separate configuration.

## Decisions

Two kinds of Databricks model answer [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) natively, neither of them a serving endpoint: the ai_decide AI Function and the System One models a workspace's Unity Gateway serves.
