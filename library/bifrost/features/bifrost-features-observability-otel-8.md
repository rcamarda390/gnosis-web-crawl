---
title: "OpenTelemetry (OTel): Popular Platform Integrations (cont. 4)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 4)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-7.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-9.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 4).

## Popular Platform Integrations (cont. 4)

> > The token is an OAuth bearer token minted from a Databricks service principal, and static tokens expire after one hour. For long-running deployments, front Bifrost with an [OpenTelemetry Collector using oauth2clientauthextension](https://learn.microsoft.com/en-us/azure/databricks/ingestion/opentelemetry/configure) to refresh the token automatically, and point collector_url / metrics_endpoint at that Collector instead. See the [Databricks OTLP setup guide](https://learn.microsoft.com/en-us/azure/databricks/ingestion/opentelemetry/configure) for creating the target tables and granting the service principal access.

> [tab] Self-Hosted
>
> Use the included Docker Compose stack or point to your own collector:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "http://your-collector:4318",
>         "trace_type": "genai_extension",
>         "protocol": "http"
>       }
>     }
>   ]
> }
> ```

## Captured Data

Each trace includes comprehensive LLM operation metadata following OpenTelemetry semantic conventions:

## Span Attributes

* Span Name: Based on request type (gen_ai.chat, gen_ai.text, gen_ai.embedding, etc.)
* Service Info: service.name=bifrost, service.version
* Provider & Model: gen_ai.provider.name, gen_ai.request.model
* Session: session.id on the root span when the request carries an x-bf-session-id header (see Session Tracking)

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

When Enterprise guardrail redaction is enabled, Bifrost applies trace redaction replacements before exporting completed traces to OTel. Exported span content receives the redacted or placeholderized value, but reversible reveal mappings are not exported. For the full mode matrix, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

## Controlling Exported Content

Two profile-level flags control how much message content leaves Bifrost:

| Flag | Effect |
| - | - |
| disable_content_logging | Drops input/output message content, prompt and instructions, model reasoning, tool definitions, and tool call arguments/results from every exported span. Metadata is still exported, including model, provider, tokens, cost, latency, status, and governance attribution. |
| disable_root_span_content | When used alone, drops content from the root span only. Bifrost duplicates input/output onto the root span for trace-level display; this removes that duplication while child spans keep full content. Useful when your backend indexes root-span attributes and you want to limit the blast radius without losing detail. disable_content_logging takes precedence: when it is enabled, child spans lose their content too. |

```json theme={null}
{
  "name": "otel",
  "config": {
    "collector_url": "http://localhost:4318",
    "trace_type": "genai_extension",
    "protocol": "http",
    "disable_content_logging": true
  }
}
```

> [!WARNING]
>
> These flags are independent of the global client.disable_content_logging, which governs the Bifrost log store only. Setting the client flag does not stop content from being exported to your OTLP collector. Set disable_content_logging on the OTel profile as well.
>
> Values captured via request_headers are attached to the root span regardless of either flag. Only enable header capture for headers you intend to export.
