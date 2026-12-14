---
title: "Export agent telemetry: Connect model and tool activity"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/connectors.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Export agent telemetry: Connect model and tool activity."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-connectors.md
---

# Export agent telemetry

> Source: https://docs.getbifrost.ai/features/agent-gateway/connectors.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Export agent telemetry: Connect model and tool activity.

## Connect model and tool activity

Pass the [context and task correlation headers](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md) when your agent calls Bifrost for LLM or MCP work. Session grouping can place requests sharing a session ID in one trace when no explicit incoming trace context takes precedence.

For a full distributed trace across your application, agent server, and Bifrost, instrument those services and propagate W3C trace context. Matching session IDs help group a conversation, but do not by themselves describe parent-child relationships across every service.

> [accordion] Why matching IDs do not always produce one trace
>
> The A2A context ID and x-bf-session-id have separate jobs. The context ID identifies the A2A conversation. The session header tells the connector which requests to group. To group A2A calls with your agent's LLM and MCP calls, send the same session header on those requests and enable group_traces_by_session.
>
> When an incoming traceparent identifies an existing distributed trace, Bifrost keeps that trace instead of assigning a trace from the session ID. Filter by session.id to find the related requests even when they belong to different distributed traces.

> [!NOTE]
>
> Dashboard raw capture and connector payload export are separate settings. Enabling Agent Gateway raw capture does not enable every connector's content export. Review the connector's content and attribute controls before exporting conversation data.

Other connectors have different output formats and configuration. See the [Datadog](by-subject/bifrost/features/bifrost-features-observability-datadog.md), [Maxim AI](by-subject/bifrost/features/bifrost-features-observability-maxim.md), or [Kafka](by-subject/bifrost/features/bifrost-features-observability-kafka.md) guide for the connector you use and the signals it supports.

Use [Troubleshooting](by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting.md) to diagnose authentication, transport, callback, or correlation failures.
