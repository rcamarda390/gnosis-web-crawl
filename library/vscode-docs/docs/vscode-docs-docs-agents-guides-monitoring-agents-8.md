---
title: "Monitor agent usage with OpenTelemetry: Trace structure by harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Trace structure by harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-9.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Trace structure by harness.

## Trace structure by harness

When OTel is enabled, the Copilot and Claude integrations described in this section are automatically instrumented. The same settings used for Local harness feature(local-harness) session traces also enable traces for these integrations.

<a name="copilot"></a>

## Copilot harness

The shared runtime for Copilot harness sessions runs in the same VS Code process as the chat extension and produces a rich trace hierarchy that includes subagents, permissions, hooks, and tool calls. The extension wrapper span (invoke_agent copilotcli, service copilot-chat) parents the runtime's native spans (service github-copilot). Both appear in the same trace in your collector.

Copilot harness sessions also show the full runtime trace hierarchy in the Agent Debug Logs panel in VS Code, identical to what appears in your trace viewer. The debug panel works even when OTel export is disabled, because the runtime's internal tracing is always active for the panel.

When OTel export is disabled, the debug panel automatically captures full prompt and response content. When OTel export is enabled, the setting(github.copilot.chat.otel.captureContent) setting controls content capture for both the debug panel and OTLP export.

## Copilot CLI (terminal session)

When you run a Copilot CLI session in the terminal (New Copilot CLI Session), it runs in a separate process. When OTel is enabled, the extension forwards COPILOT_OTEL_ENABLED and OTEL_EXPORTER_OTLP_ENDPOINT to the terminal process. Terminal traces appear as independent root traces under service github-copilot and are not linked to extension traces.

The CLI runtime only supports otlp-http. When otlp-grpc is configured, the terminal CLI still uses HTTP. Backends that serve both protocols on the same port (such as the Aspire Dashboard) work transparently.

## Claude agent

> [!NOTE]
> The Claude harness is disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), including managed telemetry settings, unless your administrator explicitly permits it. Permitting Claude doesn't make it enforce managed telemetry settings. Contact the IT team that deployed the settings to discuss access.

When OTel is enabled, Claude agent sessions produce extension-level spans under service copilot-chat that follow the GenAI semantic conventions. The extension creates spans by intercepting Claude SDK messages and proxying LLM calls through a local HTTP server.

The invoke_agent claude root span wraps each user request, with nested chat, execute_tool, and execute_hook spans. When the tool is Agent (a Claude subagent invocation), child chat and execute_tool spans are nested underneath, giving full subagent visibility.

## Filter by agent type

In your trace viewer, filter by service.name to see traces from specific agent runtimes:

| service.name | Source |
|---|---|
| copilot-chat | Foreground agent, CLI wrapper, and Claude agent spans (extension-emitted) |
| github-copilot | Shared Copilot runtime spans and CLI terminal sessions |
| claude-code | Claude Code subprocess SDK telemetry (when CLAUDE_CODE_ENABLE_TELEMETRY is forwarded) |

Within the copilot-chat service, distinguish agent types by gen_ai.agent.name:

| gen_ai.agent.name | Agent type |
|---|---|
| GitHub Copilot Chat | Foreground agent (agent mode) |
| copilotcli | Copilot wrapper span |
| claude | Claude agent |

## Use with observability backends

Copilot Chat's OTel output works with any backend that supports the OTLP protocol. Point the setting(github.copilot.chat.otel.otlpEndpoint) setting or OTEL_EXPORTER_OTLP_ENDPOINT environment variable at the backend's OTLP ingestion URL, and configure the exporter type to match the backend's protocol (otlp-http or otlp-grpc).
