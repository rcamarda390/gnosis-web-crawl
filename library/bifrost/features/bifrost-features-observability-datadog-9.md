---
title: "Datadog: Migrating from bifrost.cost.usd"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Migrating from bifrost.cost.usd."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-8.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-10.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Migrating from bifrost.cost.usd.

## Migrating from bifrost.cost.usd

The cost metric was renamed from bifrost.cost.usd to bifrost.request.cost.usd, and its type changed from Gauge to Distribution. The gauge was last-write-wins per flush window, so concurrent requests with the same tags collapsed to a single value and no query could recover the true total spend. The new name is required because Datadog permanently associates a metric name with its first-seen type per organization — orgs that previously received the gauge cannot receive the same name as a distribution.

Affected assets: any dashboards, monitors, saved views, or alerts that query bifrost.cost.usd.

To migrate:

1. Replace bifrost.cost.usd with bifrost.request.cost.usd in all queries.
2. Update aggregations for Distribution semantics — each sample is one request's cost:
   * Total spend: sum:bifrost.request.cost.usd{*} (do not append .as_count() or .rollup(sum); the sum: aggregator already returns the additive total)
   * Per-request statistics: avg:, max:, or percentile aggregators
3. Recreate monitors and alerts on the new metric, adjusting thresholds if they assumed gauge behavior (the gauge systematically under-reported under concurrent load).

bifrost.cost.usd stops receiving data once the upgrade completes; during a rolling deploy both metrics receive data, so update dashboards at or shortly after the upgrade. Historical gauge data remains queryable under the old name for Datadog's standard retention window.

## Custom Tags

All metrics include your configured custom_tags plus automatic tags for:

* provider - LLM provider (openai, anthropic, etc.)
* model - Model name
* method - Type of request (chat, embedding, etc.)
* bifrost_node - Per-instance identity (BIFROST_NODE_ID if set, otherwise hostname-pid)
* plus Bifrost-context tags when available (virtual key, selected key, team, customer, fallback index, complexity tier/mechanism)

When a routing rule references complexity_tier, two additional tags are set:

* complexity_tier - The complexity tier the request was classified into: SIMPLE, MEDIUM, or COMPLEX (Datadog normalizes tag values to lowercase, so query as simple/medium/complex)
* complexity_mechanism - How the tier was determined: semantic, decision, llm, session, or skipped when classification produced no tier

Use them to attribute cost, latency, and volume to classified complexity, e.g. sum:bifrost.request.cost.usd{complexity_tier:complex} by {model}. The raw complexity score is not exported as a metric tag because its cardinality is unbounded; it remains available in request logs and trace attributes.

## Captured Data

Each APM trace includes comprehensive LLM operation metadata:

## Span Attributes

* Span Name - Based on request type (genai.chat, genai.embedding, etc.)
* Service Info - service.name, service.version, env (Datadog's [unified service tagging](https://docs.datadoghq.com/getting_started/tagging/unified_service_tagging/): service, version, env)
* Provider & Model - gen_ai.provider.name, gen_ai.request.model

## Request Parameters

* Temperature, max\_tokens, top\_p, stop sequences
* Presence/frequency penalties
* Tool configurations and parallel tool calls
* Custom parameters via ExtraParams

## Input/Output Data

* Complete chat history with role-based messages
* Prompt text for completions
* Response content with role attribution
* Tool calls and results
* Reasoning and refusal content (when present)

When Enterprise guardrail redaction is enabled, Bifrost applies trace redaction replacements before exporting completed traces to Datadog. Exported span content receives the redacted or placeholderized value, but reversible reveal mappings are not exported. For the full mode matrix, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
