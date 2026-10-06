---
title: "Maxim AI: Trace Propagation"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/maxim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Maxim AI: Trace Propagation."
relates_to: ["bifrost-features-observability-maxim", "bifrost-features-observability-maxim-3"]
---

# Maxim AI

> Source: https://docs.getbifrost.ai/features/observability/maxim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Maxim AI: Trace Propagation.

## Trace Propagation

The plugin supports custom session, trace, and generation IDs for advanced tracing scenarios:

<Tabs group="trace-propagation">
  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()

    // Prefer typed keys from the Maxim plugin
    ctx = context.WithValue(ctx, maxim.TraceIDKey, "custom-trace-123")
    ctx = context.WithValue(ctx, maxim.GenerationIDKey, "custom-gen-456")
    ctx = context.WithValue(ctx, maxim.SessionIDKey, "user-session-789")

    // Optionally set human-friendly names
    ctx = context.WithValue(ctx, maxim.TraceNameKey, "checkout-flow")
    ctx = context.WithValue(ctx, maxim.GenerationNameKey, "rerank-step")
    ```
  </Tab>

  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "x-bf-maxim-trace-id: custom-trace-123" \
      -H "x-bf-maxim-generation-id: custom-gen-456" \
      -H "x-bf-maxim-session-id: user-session-789" \
      -H "x-bf-maxim-trace-name: checkout-flow" \
      -H "x-bf-maxim-generation-name: rerank-step" \
      -d '{"model": "gpt-4", "messages": [...]}'
    ```
  </Tab>
</Tabs>

## Custom Tags

You can add custom tags to traces for enhanced filtering and analytics:

<Tabs group="custom-tags">
  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()

    // Pass arbitrary tag key-values via context map
    tags := map[string]string{
        "environment":  "production",
        "user-id":      "user-123",
        "feature-flag": "new-ui",
    }
    ctx = context.WithValue(ctx, maxim.TagsKey, tags)
    ```
  </Tab>

  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "x-bf-maxim-environment: production" \
      -H "x-bf-maxim-user-id: user-123" \
      -H "x-bf-maxim-feature-flag: new-ui" \
      -d '{"model": "gpt-4", "messages": [...]}'
    ```

    Reserved keys are `session-id`, `trace-id`, `trace-name`, `generation-id`, `generation-name`, `log-repo-id`. All other `x-bf-maxim-*` headers are treated as tags.
  </Tab>
</Tabs>

## Shared observability dimensions

For tags that should be visible beyond Maxim, use `x-bf-dim-*` instead of `x-bf-maxim-*`.

`x-bf-dim-*` is the canonical per-request dimension prefix in Bifrost. Those dimensions are forwarded to Maxim as tags at lower priority than explicit `x-bf-maxim-*` tags, and they are also propagated to internal logs, OpenTelemetry spans, and Prometheus custom labels.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-dim-environment: production" \
  -H "x-bf-dim-team: platform" \
  -d '{"model": "gpt-4", "messages": [...]}'
```

If you send both `x-bf-dim-environment` and `x-bf-maxim-environment`, Maxim uses the explicit `x-bf-maxim-*` tag value while the shared dimension still flows to the other observability backends.

## Supported Request Types

The plugin supports the following Bifrost request types:

* Text Completion
* Chat Completion

## Monitoring & Analytics

Once configured, monitor your AI apps in the [Maxim Dashboard](https://getmaxim.ai/). Maxim is an end-to-end evaluation & observability platform built to help teams ship AI agents faster while maintaining high quality.

* **Experiment / Prompt Engineering**
  Playground++ for prompt design: versioning, comparison (A/B), visual chaining, low-code tooling.

* **Simulation & Evaluation**
  Test agents over thousands of scenarios, both automated (statistical, programmatic) and human-in-the-loop for edge cases. Custom and off-the-shelf evaluators.

* **Observability / Monitoring**
  Real-time traces, logging, debugging of multi-agent workflows, live issue tracking, alerts when quality or performance degrade.

* **Data Engine & Dataset Management**
  Support for multi-modal datasets, import & continuous curation, feedback/annotation pipelines, data splitting for experiments.

* **Governance, Security & Compliance**
  Features like SOC 2 Type II compliance, enterprise security controls, permissions, auditability.

* **Alerts & SLAs**: Threshold-based notifications to keep quality and latency in guardrails
