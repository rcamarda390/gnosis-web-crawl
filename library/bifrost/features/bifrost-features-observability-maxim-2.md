---
title: "Maxim AI: Custom Tags"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/maxim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Maxim AI: Custom Tags."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-maxim.md
  - by-subject/bifrost/features/bifrost-features-observability-maxim-3.md
---

# Maxim AI

> Source: https://docs.getbifrost.ai/features/observability/maxim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Maxim AI: Custom Tags.

## Custom Tags

You can add custom tags to traces for enhanced filtering and analytics:

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
>
> // Pass arbitrary tag key-values via context map
> tags := map[string]string{
>     "environment":  "production",
>     "user-id":      "user-123",
>     "feature-flag": "new-ui",
> }
> ctx = context.WithValue(ctx, maxim.TagsKey, tags)
> ```

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "x-bf-maxim-environment: production" \
>   -H "x-bf-maxim-user-id: user-123" \
>   -H "x-bf-maxim-feature-flag: new-ui" \
>   -d '{"model": "gpt-4", "messages": [...]}'
> ```
>
> Reserved keys are session-id, trace-id, trace-name, generation-id, generation-name, log-repo-id. All other x-bf-maxim-* headers are treated as tags.

## Shared observability dimensions

For tags that should be visible beyond Maxim, use x-bf-dim-* instead of x-bf-maxim-*.

x-bf-dim-* is the canonical per-request dimension prefix in Bifrost. Those dimensions are forwarded to Maxim as tags at lower priority than explicit x-bf-maxim-* tags, and they are also propagated to internal logs, OpenTelemetry spans, Datadog spans, and Prometheus custom labels.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-dim-environment: production" \
  -H "x-bf-dim-team: platform" \
  -d '{"model": "gpt-4", "messages": [...]}'
```

If you send both x-bf-dim-environment and x-bf-maxim-environment, Maxim uses the explicit x-bf-maxim-* tag value while the shared dimension still flows to the other observability backends.

## Supported Request Types

The plugin supports the following Bifrost request types:

* Text Completion
* Chat Completion
* Agent Gateway operations

## Agent Gateway

A2A operations use the same Maxim SDK logger and repository configuration as LLM exports, including the x-bf-maxim-log-repo-id override. Each completed gateway trace becomes a Maxim trace with an operation span. Available operation, agent, task, conversation, push-delivery, and governance identifiers are tags. Errors and streaming updates appear beneath the operation span.

Structured messages, returned tasks, artifacts, and accumulated output populate the trace input and output, with operation content also available in span metadata. Virtual-key or project content suppression removes those bodies while preserving operation metadata. Raw HTTP capture is not exported to Maxim.

The gateway's original start and end times are metadata, and each operation span has a duration_ms metric. Maxim's displayed SDK timeline uses SDK logging time; it does not reconstruct the original gateway timeline from those metadata fields.

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Monitoring & Analytics

Once configured, monitor your AI apps in the [Maxim Dashboard](https://getmaxim.ai/). Maxim is an end-to-end evaluation & observability platform built to help teams ship AI agents faster while maintaining high quality.

* Experiment / Prompt Engineering
  Playground++ for prompt design: versioning, comparison (A/B), visual chaining, low-code tooling.

* Simulation & Evaluation
  Test agents over thousands of scenarios, both automated (statistical, programmatic) and human-in-the-loop for edge cases. Custom and off-the-shelf evaluators.

* Observability / Monitoring
  Real-time traces, logging, debugging of multi-agent workflows, live issue tracking, alerts when quality or performance degrade.

* Data Engine & Dataset Management
  Support for multi-modal datasets, import & continuous curation, feedback/annotation pipelines, data splitting for experiments.

* Governance, Security & Compliance
  Features like SOC 2 Type II compliance, enterprise security controls, permissions, auditability.

* Alerts & SLAs: Threshold-based notifications to keep quality and latency in guardrails
