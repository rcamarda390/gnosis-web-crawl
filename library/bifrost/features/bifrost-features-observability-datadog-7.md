---
title: "Datadog: Prompt Tracking"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Prompt Tracking."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-6.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-8.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Prompt Tracking.

## Prompt Tracking

A request that names a stored prompt (x-bf-prompt-id) carries that prompt's ID and version
on its LLM Observability span. Datadog uses them for the prompt breakdown in the cost view,
for prompt-version comparison, and for filtering traces by prompt.

The prompt ID, name and version are also sent as span tags and as metric tags, so cost and
latency can be broken down by prompt version in dashboards. They are only present on
requests that used a stored prompt.

Prompt tracking is part of exported content: with disable_content_logging set, or a prompt
that has no ID, nothing is annotated.

## Grouping Cost by Attribution

Datadog's cost and token metrics carry only a fixed set of dimensions of their own. Bifrost
propagates its attribution onto them, so spend is groupable by team, customer, virtual key,
project, business unit and user with no configuration:

```
team_name   customer_name   virtual_key_name   project_name   business_unit_name   user_name
```

Names rather than IDs: the *_id tags are UUIDs, which group poorly in a cost view and
multiply cost-metric cardinality on the Datadog side for no gain. A tag with no value on a
given span is skipped for that span, so a request without governance attribution simply
contributes nothing to that breakdown.

user_name is the expensive one. The others are bounded by how many teams, customers,
virtual keys, projects and business units exist; users are not, so this is the key most
likely to grow your cost-metric series count. Datadog can drop a tag server-side if it
does.

## Renamed Token and Cost Metrics

Six span metrics now use the names Datadog recognises, which is what lets cached tokens and
cost appear in the LLM Observability cost view:

| Previous name | Current name |
| - | - |
| cached_read_tokens | cache_read_input_tokens |
| cached_write_tokens | cache_write_input_tokens |
| reasoning_tokens | reasoning_output_tokens |
| time_to_first_token_ms | time_to_first_token (seconds) |
| input_cached_read_cost | cache_read_input_cost |
| input_cached_write_cost | cache_write_input_cost |

The previous names are still sent alongside the current ones, so existing dashboards keep
working. They are deprecated and will be removed in a future release. Update any saved query
or dashboard that reads @metrics.<previous name>.

## Dimensions in Metrics

Per-request dimensions sent as x-bf-dim-* headers reach Datadog APM spans automatically — every span attribute becomes a tag, so x-bf-dim-team: platform appears as team:platform on the request span with no configuration.

Metrics are opt-in. DogStatsD tags are not added unless the dimension is named in metric_dimensions:

```json theme={null}
{
  "metric_dimensions": ["team", "environment"]
}
```

With that config, x-bf-dim-team: platform adds team:platform to every bifrost.* metric. A dimension not listed is ignored for metrics (it still reaches spans).

> [!WARNING]
>
> Dimension names and values are operator-defined and unbounded. Each name added here multiplies metric series by that dimension's distinct values, and every new tag key counts toward Datadog's custom-metric cardinality. List only low-cardinality dimensions — environment or region, not user_id or request_id.

> [!NOTE]
>
> Prometheus has the same opt-in model via its custom_labels setting. Per-user attribution without the cardinality cost is available from BigQuery columns or Splunk event fields.
