---
title: "Migrating to v2.0.0: Breaking Change 6: Legacy Observability Attribute Aliases Were Removed"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v2.0.0: Breaking Change 6: Legacy Observability Attribute Aliases Were Removed."
relates_to: ["bifrost-migration-guides-v2-0-0", "bifrost-migration-guides-v2-0-0-6", "bifrost-migration-guides-v2-0-0-8"]
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v2.0.0: Breaking Change 6: Legacy Observability Attribute Aliases Were Removed.

## Breaking Change 6: Legacy Observability Attribute Aliases Were Removed

Earlier releases emitted several values twice: once under a legacy Bifrost-specific or pre-semconv key and once under the canonical Bifrost or OpenTelemetry semantic-convention key. v2.0.0 stops emitting the legacy aliases and keeps the canonical keys.

**What changed:** exported spans no longer contain the legacy keys in the tables below. The OpenTelemetry and Prometheus metric instrument names did not change, but dashboards, alerts, processors, and recording rules that read these span attributes must use the canonical keys. Some values also changed type or unit as noted.

**Who is affected:** deployments with custom dashboards, alerts, collector processors, log pipelines, or queries that reference the removed keys; Go code that imports the removed `schemas.Attr*` constants; and callers that used `x-bf-prom-*` request headers as Prometheus label dimensions.

**How to fix it:** replace every legacy key with its canonical key before upgrading.

## Bifrost-internal attributes

These values describe Bifrost routing or governance, so their canonical namespace is `bifrost.*`, not `gen_ai.*`:

| Removed key | Canonical key |
| - | - |
| `gen_ai.request_id` | `bifrost.request.id` |
| `gen_ai.virtual_key_id` | `bifrost.virtual_key.id` |
| `gen_ai.virtual_key_name` | `bifrost.virtual_key.name` |
| `gen_ai.selected_key_id` | `bifrost.selected_key.id` |
| `gen_ai.selected_key_name` | `bifrost.selected_key.name` |
| `gen_ai.routing_rule_id` | `bifrost.routing_rule.id` |
| `gen_ai.routing_rule_name` | `bifrost.routing_rule.name` |
| `gen_ai.team_id` | `bifrost.team.id` |
| `gen_ai.team_name` | `bifrost.team.name` |
| `gen_ai.customer_id` | `bifrost.customer.id` |
| `gen_ai.customer_name` | `bifrost.customer.name` |
| `gen_ai.number_of_retries` | `bifrost.retries` |
| `gen_ai.fallback_index` | `bifrost.fallback_index` |
| `retry.count` | `bifrost.retries` |

## OpenTelemetry semantic-convention attributes

| Removed key | Canonical key | Migration note |
| - | - | - |
| `gen_ai.request.n` | `gen_ai.request.choice.count` | Same numeric value |
| `gen_ai.request.dimensions` | `gen_ai.embeddings.dimension.count` | Same numeric value |
| `gen_ai.request.encoding_format` | `gen_ai.request.encoding_formats` | Value changes from a string to a string array |
| `gen_ai.response.time_to_first_token` | `gen_ai.response.time_to_first_chunk` | Value changes from nanoseconds to seconds |
| `gen_ai.usage.prompt_tokens` | `gen_ai.usage.input_tokens` | Same numeric value |
| `gen_ai.usage.completion_tokens` | `gen_ai.usage.output_tokens` | Same numeric value |
| `gen_ai.usage.prompt_token_details.cached_read_tokens` | `gen_ai.usage.cache_read.input_tokens` | Same numeric value |
| `gen_ai.usage.input_token_details.cached_read_tokens` | `gen_ai.usage.cache_read.input_tokens` | Same numeric value |
| `gen_ai.usage.prompt_token_details.cached_write_tokens` | `gen_ai.usage.cache_creation.input_tokens` | Same numeric value |
| `gen_ai.usage.input_token_details.cached_write_tokens` | `gen_ai.usage.cache_creation.input_tokens` | Same numeric value |
| `gen_ai.usage.completion_token_details.reasoning_tokens` | `gen_ai.usage.reasoning.output_tokens` | Same numeric value |
| `gen_ai.usage.output_token_details.reasoning_tokens` | `gen_ai.usage.reasoning.output_tokens` | Same numeric value |
| `gen_ai.error.type` | `error.type` | Uses the general OpenTelemetry error semantic convention |

Attributes not listed here remain available. In particular, canonical GenAI attributes such as `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.usage.total_tokens`, and `gen_ai.usage.cost` were not removed.

## Prometheus custom-dimension headers

`x-bf-prom-*` headers are no longer accepted as Prometheus custom-label sources. Replace them with the unified `x-bf-dim-*` prefix and keep the corresponding label in the telemetry plugin's custom-label configuration:

```http theme={null}
# Before
x-bf-prom-environment: production

# After
x-bf-dim-environment: production
```

The removed prefix is swallowed by the HTTP transport and is not forwarded upstream, but it no longer produces a metric label.

***
