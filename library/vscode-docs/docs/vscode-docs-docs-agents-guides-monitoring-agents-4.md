---
title: "Monitor agent usage with OpenTelemetry: Events"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Events."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-5.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Events.

## Events

| Event | Description |
|---|---|
| gen_ai.client.inference.operation.details | Full LLM call metadata with model, tokens, and finish reason |
| copilot_chat.session.start | Emitted when a new chat session begins |
| copilot_chat.tool.call | Per-tool invocation with timing and error details |
| copilot_chat.agent.turn | Per-turn LLM round-trip with token counts |
| copilot_chat.edit.feedback | User accepted or rejected a file-level agent edit |
| copilot_chat.edit.hunk.action | User accepted or rejected an individual hunk |
| copilot_chat.inline.done | Inline chat edit was accepted or rejected |
| copilot_chat.edit.survival | Periodic measurements of how much AI-generated code survives after acceptance |
| copilot_chat.user.feedback | User voted on a chat response (thumbs up or down) |
| copilot_chat.cloud.session.invoke | A cloud or remote agent session was started |

## Resource attributes

All signals carry these resource attributes:

| Attribute | Value |
|---|---|
| service.name | copilot-chat (configurable with OTEL_SERVICE_NAME) |
| service.version | Extension version |
| session.id | Unique per VS Code window |

Add custom resource attributes with OTEL_RESOURCE_ATTRIBUTES to filter by team, department, or other organizational boundaries:

```bash
export OTEL_RESOURCE_ATTRIBUTES="team.id=platform,department=engineering"
```

## Identity capture

For Local harness sessions feature(local-harness), identity capture can attribute agent activity to an individual developer and machine. When enabled, telemetry includes:

* user.name on agent invocation spans, including subagent and inline chat spans.
* process.user.name and host.name as resource attributes.

Enable identity capture with setting(github.copilot.chat.otel.captureIdentity) or COPILOT_OTEL_CAPTURE_IDENTITY=true. This control is independent of content capture.

> [!CAUTION]
> Identity attributes can identify a developer and their machine. Enable identity capture only when your organization has an appropriate purpose, access controls, and retention policy for this data.

> [!NOTE]
> Identity capture currently applies only to Local harness feature(local-harness) sessions. Telemetry from the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md) process doesn't include these identity attributes.

## Content capture

By default, no prompt content, responses, or tool arguments are captured. Only metadata like model names, token counts, and durations are included.

To capture full content, enable the setting(github.copilot.chat.otel.captureContent) setting or set COPILOT_OTEL_CAPTURE_CONTENT=true. This populates span attributes with full prompt messages, response messages, system prompts, tool schemas, tool arguments, and tool results.

> [!CAUTION]
> Content capture can include sensitive information such as code, file contents, and user prompts. Only enable this in trusted environments.

## Enable OTel monitoring

OTel activates when any of the following conditions is true:

* setting(github.copilot.chat.otel.enabled) is true
* setting(github.copilot.chat.otel.dbSpanExporter.enabled) is true
* COPILOT_OTEL_ENABLED=true
* OTEL_EXPORTER_OTLP_ENDPOINT is set
