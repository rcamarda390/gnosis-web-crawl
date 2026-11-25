---
title: "Datadog: Grouping APM Traces by Session"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Grouping APM Traces by Session."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-4.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-6.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Grouping APM Traces by Session.

## Grouping APM Traces by Session

By default, every request is its own APM trace, so a multi-turn conversation appears as many separate traces in the APM trace view. (Cross-trace grouping normally lives in LLM Observability sessions, a separate product from APM.) Enable group_traces_by_session to instead group every request sharing the same x-bf-session-id into a single APM trace, where each request renders as a top-level sibling span:

```json theme={null}
{
  "group_traces_by_session": true
}
```

```bash theme={null}
# Both requests below land in the same APM trace
curl ... -H "x-bf-session-id: user-123-session-456" -d '{...}'
curl ... -H "x-bf-session-id: user-123-session-456" -d '{...}'
```

Bifrost derives a stable Datadog trace ID from the x-bf-session-id value, so all requests carrying that header resolve to the same trace.

> [!NOTE]
>
> * Agent mode only. APM spans are emitted only in agent mode. In agentless mode the plugin emits LLM Observability spans only, which already group via session tracking.
> * W3C traceparent takes precedence. If a request carries an inbound traceparent header, it stays on that distributed trace and is not regrouped by session.
> * APM traces are not built for long-lived sessions. Datadog has practical limits on spans-per-trace and trace-assembly windows; very long sessions may render with large time gaps or be truncated. For long conversations, prefer LLM Observability sessions.

## W3C Distributed Tracing

The plugin supports [W3C Trace Context](https://www.w3.org/TR/trace-context/) for distributed tracing across services. When your upstream service sends a traceparent header, Bifrost automatically links its spans as children of the parent trace.

```bash theme={null}
curl -X POST https://your-bifrost-gateway/v1/chat/completions \
  -H "Authorization: Bearer $API_KEY" \
  -H "traceparent: 00-0af7651916cd43dd8448eb211c80319c-b7ad6b7169203331-01" \
  -d '{...}'
```

This enables:

* End-to-end visibility - See LLM calls in the context of your full application trace
* Cross-service correlation - Link frontend requests → backend services → Bifrost → LLM providers
* Latency attribution - Understand how LLM latency contributes to overall request time

The traceparent header format follows the W3C standard:

```
traceparent: {version}-{trace-id}-{parent-id}-{trace-flags}
```

All Datadog APM spans created by Bifrost will be linked to the parent span, appearing as children in the Datadog trace view.

A tracestate header sent alongside traceparent is carried through as well. This matters
when the calling service runs a Datadog tracing library with LLM Observability enabled: its
vendor entry holds the ML app and parent of the caller's LLM Observability trace, and
without it those are lost at the gateway. A propagated ML app takes precedence over the one
Bifrost is configured with, so gateway traffic is attributed to the calling application.

```bash theme={null}
curl -X POST https://your-bifrost-gateway/v1/chat/completions \
  -H "Authorization: Bearer $API_KEY" \
  -H "traceparent: 00-0af7651916cd43dd8448eb211c80319c-b7ad6b7169203331-01" \
  -H "tracestate: dd=s:2;t.llmobs_ml_app:checkout-agent" \
  -d '{...}'
```

Callers that do not send a tracestate, including services using a vendor-neutral tracing
library, are unaffected: the parent is linked from traceparent as before.
