---
title: "OpenTelemetry (OTel): Grouping Traces by Session"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Grouping Traces by Session."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-2", "bifrost-features-observability-otel-4"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Grouping Traces by Session.

## Grouping Traces by Session

By default, each request Bifrost handles becomes its own OTEL trace (still tagged with `session.id` as described above). Enable `group_traces_by_session` to instead group every request that carries the same `x-bf-session-id` header into a **single trace**, with each request's root span appearing as a top-level sibling under that trace. This is useful for viewing a multi-turn conversation or agent run as one trace in your backend.

```json theme={null}
{
  "group_traces_by_session": true
}
```

When enabled, requests sharing a session ID adopt a deterministic trace ID derived from that session ID, so they land in the same trace regardless of which Bifrost node handled them.

<Note>
  An inbound [W3C `traceparent`](https://www.w3.org/TR/trace-context/) always takes precedence: a request that arrives on a distributed trace stays on that trace and is **not** regrouped by session. Session grouping only applies to requests that have a session ID but no incoming trace context.

  Because all requests in a session share one trace, very long-lived sessions produce large traces. Use a session scope that matches how you want to view activity in your backend.
</Note>

To send a session ID, pass the [`x-bf-session-id`](/providers/request-options) header on each request you want grouped together.

<Info>Coding-harness session header fallback is available in **Bifrost v2.0.0 and above**.</Info>

Requests from a coding harness need no Bifrost-specific header: when `x-bf-session-id` is absent, Bifrost adopts the harness's own session header (Claude Code, Codex CLI, and OpenCode are recognized). That populates `session.id` on every request in the run; enable `group_traces_by_session` to collapse the run into a single trace. See [Coding Harness Headers](/providers/request-options#session-stickiness-session-id) for the full list.

***

## Setup

<Tabs group="setup-method">
  <Tab title="UI">
    <img src="https://mintcdn.com/bifrost/pMEtHOAW182_aOFs/media/otel-ui-setup.png?fit=max&auto=format&n=pMEtHOAW182_aOFs&q=85&s=0282ac132402686f6ce3febeac6ae6db" alt="Otel UI setup" width="2140" height="936" data-path="media/otel-ui-setup.png" />
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    package main

    import (
        "context"
        bifrost "github.com/maximhq/bifrost/core"
        "github.com/maximhq/bifrost/core/schemas"
        "github.com/maximhq/bifrost/framework/pricing"
        otel "github.com/maximhq/bifrost/plugins/otel"
    )

    func main() {
        ctx := context.Background()
        logger := schemas.NewLogger()

        // Initialize pricing manager (required for cost calculation)
        pricingManager := pricing.NewPricingManager(logger)

        // Initialize OTel plugin
        otelPlugin, err := otel.Init(ctx, &otel.Config{
            ServiceName:  "bifrost",
            CollectorURL: "http://localhost:4318/v1/traces",
            TraceType:    otel.TraceTypeGenAIExtension,
            Protocol:     otel.ProtocolHTTP,
            Headers: map[string]string{
                "Authorization": "env.OTEL_API_KEY",
            },
        }, logger, pricingManager)
        if err != nil {
            panic(err)
        }

        // Initialize Bifrost with the plugin
        client, err := bifrost.Init(ctx, schemas.BifrostConfig{
            Account: &yourAccount,
            LLMPlugins: []schemas.LLMPlugin{otelPlugin},
        })
        if err != nil {
            panic(err)
        }
        defer client.Shutdown()

        // All requests are now traced to OTel collector
    }
    ```
  </Tab>

  <Tab title="config.json">
    For Gateway mode, configure via `config.json`:
