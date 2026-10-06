---
title: "Datadog: Captured Data"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Datadog: Captured Data."
relates_to: ["bifrost-features-observability-datadog", "bifrost-features-observability-datadog-6", "bifrost-features-observability-datadog-8"]
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Datadog: Captured Data.

## Captured Data

Each APM trace includes comprehensive LLM operation metadata:

## Span Attributes

* **Span Name** - Based on request type (`genai.chat`, `genai.embedding`, etc.)
* **Service Info** - `service.name`, `service.version`, `env` (Datadog's [unified service tagging](https://docs.datadoghq.com/getting_started/tagging/unified_service_tagging/): `service`, `version`, `env`)
* **Provider & Model** - `gen_ai.provider.name`, `gen_ai.request.model`

## Request Parameters

* Temperature, max\_tokens, top\_p, stop sequences
* Presence/frequency penalties
* Tool configurations and parallel tool calls
* Custom parameters via `ExtraParams`

## Input/Output Data

* Complete chat history with role-based messages
* Prompt text for completions
* Response content with role attribution
* Tool calls and results
* Reasoning and refusal content (when present)

When Enterprise guardrail redaction is enabled, Bifrost applies trace redaction replacements before exporting completed traces to Datadog. Exported span content receives the redacted or placeholderized value, but reversible reveal mappings are not exported. For the full mode matrix, see [Guardrail Redaction](/enterprise/guardrails/redaction).

## Controlling Exported Content

Set `disable_content_logging: true` to stop message content from reaching Datadog. Input and output messages, prompt and instructions, embedding inputs, model reasoning, and tool definitions, calls, and results are dropped from both APM spans and LLM Observability payloads. Metadata is still exported, including model, provider, tokens, cost, latency, status, and governance attribution, so metrics and dashboards are unaffected.

```json theme={null}
{
  "name": "datadog",
  "config": {
    "agent_addr": "localhost:8126",
    "disable_content_logging": true
  }
}
```

<Warning>
  This flag is **independent** of the global `client.disable_content_logging`, which governs the Bifrost log store only. Setting the client flag does not stop content from reaching Datadog. Set `disable_content_logging` on the Datadog connector as well.

  It also does **not** cover attribution identifiers. Metric tags continue to include `user_id`, `user_name`, `team_ids`, `team_names`, `customer_ids`, `customer_names`, `business_unit_ids`, `business_unit_names`, `project_id`, and `project_name`. If end-user identifiers are sensitive in your deployment, treat that as a separate concern from content logging.

  Values captured via `request_headers` are attached to spans regardless of this flag. Only enable header capture for headers you intend to export.
</Warning>

## Performance Metrics

* Token usage (prompt, completion, total)
* Cost calculations in USD
* Latency and timing (start/end timestamps)
* Time to first token (streaming)
* Error details with status codes

## Bifrost Context

* Virtual key ID and name
* Selected key ID and name
* Team ID and name
* Customer ID and name
* Complexity tier and mechanism (only when a routing rule references `complexity_tier`)
* Retry count and fallback index

***
