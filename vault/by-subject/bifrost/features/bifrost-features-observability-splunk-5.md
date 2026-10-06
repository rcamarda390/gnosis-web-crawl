---
title: "Splunk: Attribution fields"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Splunk: Attribution fields."
relates_to: ["bifrost-features-observability-splunk", "bifrost-features-observability-splunk-4", "bifrost-features-observability-splunk-6"]
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Splunk: Attribution fields.

## Attribution fields

Bifrost attributes each request to a virtual key, user, team, customer, business unit, and project. Because a request can be attributed to a *set* (multi-tenant), the connector shapes attribution differently for events and metrics:

* **Events** carry one **multi-value** field per dimension (`team_ids`, `team_names`, `customer_ids`, `customer_names`, `business_unit_ids`, `business_unit_names`) as native JSON arrays, so `customer_ids=acme` matches a member of the set. Virtual-key, user, and project attribution stay scalar (`virtual_key_id`, `virtual_key_name`, `user_id`, `user_name`, `project_id`, `project_name`), since a request is scoped to at most one project.
* **Metrics** dimensions must be scalar (a comma-joined value would break `mstats ... BY`), so metric dimensions keep the **singular** form (`customer_id`, `team_id`, ...). Multi-tenant metric attribution reflects the primary tenant only.

<Note>
  The event field names (`*_ids` / `*_names`) are Splunk-specific and differ from the singular tags used by other connectors. Build your SPL against the plural, multi-value field names.
</Note>

***

## Metrics reference

With `enable_metrics` on, the connector emits the following metrics to the metrics index. Metric names match the Bifrost metric contract used across connectors.

| Metric | Description | Dimensions |
| - | - | - |
| `bifrost.requests.total` | Total LLM requests | provider, model, method |
| `bifrost.success.total` | Successful requests | provider, model, method |
| `bifrost.errors.total` | Failed requests | provider, model, method, reason |
| `bifrost.latency.seconds` | Request latency | provider, model, method |
| `bifrost.tokens.input` | Input/prompt tokens | provider, model |
| `bifrost.tokens.output` | Output/completion tokens | provider, model |
| `bifrost.tokens.total` | Total tokens (input + output) | provider, model |
| `bifrost.request.cost.usd` | Per-request cost in USD | provider, model |
| `bifrost.cache.hits` | Cache hits | provider, model, cache\_type |
| `bifrost.stream.first_token_latency` | Time to first token (streaming) | provider, model |
| `bifrost.stream.inter_token_latency` | Inter-token latency (streaming) | provider, model |
| `bifrost.mcp.client.operation.duration` | Duration of an MCP tool call | mcp\_method, mcp\_tool\_name, network\_transport, error\_type, and attribution |

Every metric also carries your configured `custom_fields` and the scalar attribution dimensions.

***

## Controlling exported content

By default, events include prompt and response content. Because Splunk is priced on ingest volume, set `disable_content_logging: true` to drop message content from events before they are sent:

```json theme={null}
{
  "name": "splunk",
  "config": {
    "endpoint": "https://localhost:8088",
    "disable_content_logging": true
  }
}
```

Input and output messages, prompt/instructions, embedding inputs, reasoning, and tool definitions/calls/results are dropped. Metadata is still exported (model, provider, tokens, cost, latency, status, and attribution), so metrics and dashboards are unaffected.

<Warning>
  This flag is **independent** of the global `client.disable_content_logging`, which governs the Bifrost log store only. Setting the client flag does not stop content from reaching Splunk; set `disable_content_logging` on the Splunk connector as well.

  It also does **not** cover attribution identifiers, which remain on events and metrics. Values captured via `request_headers` are attached regardless of this flag, so only enable header capture for headers you intend to export. Prefer an explicit allowlist of exact header names: wildcard patterns (`*`, `x-custom-*`) can export sensitive headers such as `Authorization`.
</Warning>

***
