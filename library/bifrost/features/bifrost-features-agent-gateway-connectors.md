---
title: "Export agent telemetry"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/connectors.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Export agent telemetry."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-connectors-2.md
---

# Export agent telemetry

> Source: https://docs.getbifrost.ai/features/agent-gateway/connectors.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Export agent telemetry.

> Inspect A2A operations in your OpenTelemetry backend and connect them to model and tool activity.

Agent Logs is the dashboard view of gateway activity. Observability connectors send completed traces to your monitoring backend. Use the [OpenTelemetry connector](by-subject/bifrost/features/bifrost-features-observability-otel.md) when you want to inspect agent traffic alongside the rest of your service's traces.

## Configure OpenTelemetry

Follow the [OpenTelemetry guide](by-subject/bifrost/features/bifrost-features-observability-otel.md) to connect your collector. For deployment configuration, see the [config.json plugin settings](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins.md) or [Helm plugin settings](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md).

## Find an agent operation

A2A operation spans carry attributes that identify the work:

| Attribute | What it identifies |
| - | - |
| gen_ai.agent.name | Registered agent name. |
| bifrost.a2a.operation.name | Gateway operation, including protocol and push operations. |
| a2a.method.name | A2A v1 JSON-RPC method, when applicable. |
| a2a.task.id | Task ID supplied in the request, when available. |
| gen_ai.conversation.id | Context ID supplied in a message request, when available. |
| bifrost.a2a.upstream.transport | Transport Bifrost used to call the agent. |
| error.type | Error classification for a failed operation. |

Look for the operation and IDs relevant to your request. The first message often creates its task and context IDs in the response, so that operation's span can lack both IDs. Subsequent message requests can carry both; task operations such as GetTask carry the requested task ID. Discovery and early failures may also lack these IDs.

For example, a successful JSON-RPC message produces an operation span like this. The values below show the fields to look for, with a sample agent name:

```text theme={null}
span: a2a.send_message.library-research
kind: CLIENT
status: OK
gen_ai.operation.name: invoke_agent
gen_ai.agent.name: library-research
bifrost.a2a.operation.name: SendMessage
a2a.method.name: SendMessage
bifrost.a2a.upstream.transport: JSONRPC
```

The connector also records a2a.client.operation.duration in seconds, with operation and available transport, method, error, and governance dimensions. This measures the gateway operation; it is not the model's token-generation metric.
