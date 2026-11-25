---
title: "Datadog: Plugin Span Filtering (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Plugin Span Filtering (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-10.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-12.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Plugin Span Filtering (cont. 1).

## Plugin Span Filtering (cont. 1)

Plugin names: list each plugin using the exact name shown for it in the Configure Plugin Tracing sheet — this is the same name that appears in the span (plugin.<name>.<stage>), and it is what the filter matches against. Note that some plugins are registered under a different name than their config key: the enterprise prompts and governance plugins appear as enterprise-prompts and enterprise-governance (not prompts/governance). Common names include telemetry, logging, otel, semantic_cache, compat, maxim, enterprise-prompts, enterprise-governance, datadog, bigquery, guardrails, adaptive-loadbalancer, and model-catalog-resolver. The exact set depends on which plugins are loaded in your deployment.

When a plugin span is filtered out, its children are automatically re-parented to the nearest exported ancestor so the trace hierarchy stays connected. The filter applies to APM trace spans only; it does not change DogStatsD metrics, which are never derived from plugin spans.

> [!NOTE]
>
> Each observability connector has its own independent plugin_span_filter — filtering plugin spans for Datadog does not affect OTEL, BigQuery, or any other connector. plugin_span_filter follows the standard plugin config precedence rules; to make a config.json value override UI-saved DB settings on restart, set source_of_truth: "config.json". See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) for details.

## Supported Request Types

The Datadog plugin captures all Bifrost request types:

| Request Type | Span Name | LLM Obs Type |
| - | - | - |
| Chat Completion | genai.chat | LLM Span |
| Chat Completion (streaming) | genai.chat | LLM Span |
| Text Completion | genai.text | LLM Span |
| Text Completion (streaming) | genai.text | LLM Span |
| Embeddings | genai.embedding | Embedding Span |
| Speech Generation | genai.speech | Task Span |
| Speech Generation (streaming) | genai.speech | Task Span |
| Transcription | genai.transcription | Task Span |
| Transcription (streaming) | genai.transcription | Task Span |
| Responses API | genai.responses | LLM Span |
| Responses API (streaming) | genai.responses | LLM Span |

## When to Use

### Datadog Plugin

Choose the Datadog plugin when you:

* Use Datadog as your primary observability platform
* Want native LLM Observability integration with ML App grouping
* Need seamless correlation with existing Datadog APM traces via W3C distributed tracing
* Require Datadog-specific features like notebooks and dashboards
* Want session tracking for conversation flows

### vs. OTel Plugin

Use the [OTel plugin](by-subject/bifrost/features/bifrost-features-observability-otel.md) when you:

* Need multi-vendor observability (send to multiple backends)
* Are using Datadog via an OpenTelemetry Collector
* Want vendor flexibility to switch backends without code changes
* Prefer standardized OpenTelemetry semantic conventions

> [!NOTE]
>
> You can use both plugins simultaneously if needed. The Datadog plugin provides native integration while OTel can send to additional backends.

### vs. Built-in Observability

Use [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for:

* Local development and testing
* Simple self-hosted deployments
* No external dependencies required
* Direct database access to logs
