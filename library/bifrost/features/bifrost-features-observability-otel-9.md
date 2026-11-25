---
title: "OpenTelemetry (OTel): Excluding Attributes"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Excluding Attributes."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-8.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-10.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Excluding Attributes.

## Excluding Attributes

Some span attributes are large and not needed downstream. Tool definitions are a common example. List the attribute names you want left out of exported spans:

```json theme={null}
{
  "excluded_attributes": ["gen_ai.request.tools"]
}
```

Names are matched exactly, as they appear on the exported span. A name that does not match any attribute is ignored, so a typo silently has no effect. Check the spelling against a span you have already received.

The raw payload attributes can be excluded the same way. Naming bifrost.raw_request or bifrost.raw_response keeps that body off exported spans while leaving the other one in place, which is finer-grained than turning export_raw_payloads off entirely.

> [!NOTE]
>
> Excluding an attribute controls what is exported, not what Bifrost collects. To stop provider-side raw-body capture, turn store_raw_request_response off on the provider. To stop OTEL raw-payload assembly and export, disable export_raw_payloads on every profile.

## Raw Provider Payloads

export_raw_payloads attaches the raw bodies Bifrost exchanged with the provider to LLM spans, as bifrost.raw_request and bifrost.raw_response. This is what makes the provider's wire format visible in Langfuse or any other OTLP backend.

```json theme={null}
{
  "export_raw_payloads": true
}
```

Three conditions must all hold, and any one of them left unset means nothing is exported:

1. The provider must capture them — store_raw_request_response on the provider config.
2. This profile must opt in — export_raw_payloads. Other profiles on the same collector are unaffected.
3. disable_content_logging must be false. It always wins: raw bodies are content.

> [!WARNING]
>
> Guardrail redaction still applies: literal replacements are applied to raw bodies before export, the same as to normalized message content. What raw bodies add is *surface* — they carry provider-specific fields, and anything a plugin rewrote on the way out, that the normalized view never exposes. Treat them as the broadest export Bifrost offers and enable them only where the collector is trusted with that. Bodies over 256 KB are dropped rather than truncated.

> [!NOTE]
>
> Nothing is built unless a connector asks for it. With no profile setting export_raw_payloads, the tracer never assembles raw bodies at all, so there is no cost to leaving it off.

## Performance Metrics

* Token usage (prompt, completion, total)
* Cost calculations in dollars
* Latency and timing (start/end timestamps)
* Error details with status codes

For streaming requests, two time-to-first-token values are exported, and they answer
different questions:

| Attribute | Unit | Measures |
| - | - | - |
| bifrost.response.time_to_first_token_ms | milliseconds | Request received to first chunk — the full wait a client experiences, including queueing, plugin hooks, key selection and the provider's own time to first byte |
| gen_ai.response.time_to_first_chunk | seconds | First chunk measured from provider stream setup, so it reflects only the provider's streaming behaviour |

Use bifrost.response.time_to_first_token_ms for latency dashboards and alerting that
should track what callers actually see. It is set on both the llm.call span and the
root span, so a trace-level dashboard can read it without drilling in.

## Failed Requests

Failures are classified on the root span as well as the llm.call span, so a dashboard
built on root spans can distinguish causes rather than seeing only an HTTP status:

| Attribute | Description |
| - | - |
| bifrost.error.type | Normalized failure category, identical to the error_type metric label |
| error.type | The provider's or Bifrost's own error type |
| gen_ai.error | The error message |
| gen_ai.error.code | The error code, when the provider supplies one |

This also covers requests rejected before they reach a provider — no key supports the
requested model, a governance refusal, an unknown model. Those carry the requested model
and provider too, so they can be grouped the same way as provider-side failures.
