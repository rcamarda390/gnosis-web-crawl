---
title: "Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 3)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 3)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-8.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 3).

## VS Code enterprise policy reference (cont. 3)

| Policy<br>Setting ID | Description |
|:--|:--|
| Claude3PIntegration<br>setting(chat.agentHost.claudeAgent.enabled)<br>setting(github.copilot.chat.claudeAgent.enabled) | <span data-min-version="1.113">Enable Claude Agent sessions in VS Code. Start and resume agentic coding sessions powered by Anthropic Claude Agent SDK directly in the editor. Uses your existing Copilot subscription.</span> |
| Codex3PIntegration<br>setting(chat.agentHost.codexAgent.enabled) | <span data-min-version="1.126">Enable Codex Agent sessions in VS Code. Start and resume agentic coding sessions powered by OpenAI Codex. Usage can be routed through GitHub Copilot or authenticated directly with an OpenAI account.</span> |
| ChatAgentHostCustomTerminalTool<br>setting(chat.agentHost.customTerminalTool.enabled) | <span data-min-version="1.137">Enable the Agent Host custom terminal tool override for Copilot SDK sessions.</span> |
| ChatAgentHostGitHubEnvironments<br>setting(chat.agentHost.githubEnvironments.enabled) | <span data-min-version="1.144">Controls whether this machine can be shared as a GitHub environment and connect to other shared machines through Mission Control.</span> |
| CopilotOtelCaptureContent<br>setting(chat.agentHost.otel.captureContent)<br>setting(github.copilot.chat.otel.captureContent) | <span data-min-version="1.127">Controls whether Copilot OpenTelemetry export captures prompt, response, and tool content.</span> |
| CopilotOtelCaptureIdentity<br>setting(github.copilot.chat.otel.captureIdentity) | <span data-min-version="1.140">Controls whether Copilot OpenTelemetry captures the authenticated account name, operating system username, and machine hostname. Independent of content capture.</span> |
| CopilotOtelEnabled<br>setting(chat.agentHost.otel.enabled)<br>setting(github.copilot.chat.otel.enabled) | <span data-min-version="1.127">Controls whether Copilot OpenTelemetry export is enabled. When managed, users cannot override the enterprise value.</span> |

## VS Code enterprise policy reference (cont. 4)

| Policy<br>Setting ID | Description |
|:--|:--|
| CopilotOtelProtocol<br>setting(chat.agentHost.otel.exporterType)<br>setting(github.copilot.chat.otel.exporterType) | <span data-min-version="1.127">Controls the enterprise-managed OTLP protocol for Copilot OpenTelemetry export.</span> |
| CopilotOtelHeaders<br>setting(github.copilot.chat.otel.headers) | <span data-min-version="1.127">Controls the enterprise-managed OTLP exporter headers for Copilot OpenTelemetry export.</span> |
| CopilotOtelEndpoint<br>setting(chat.agentHost.otel.otlpEndpoint)<br>setting(github.copilot.chat.otel.otlpEndpoint) | <span data-min-version="1.127">Controls the enterprise-managed OTLP collector endpoint for Copilot OpenTelemetry export.</span> |
| CopilotOtelOtlpProtocol<br>setting(github.copilot.chat.otel.protocol) | <span data-min-version="1.127">Controls the enterprise-managed OTLP wire protocol (protobuf vs JSON) for Copilot OpenTelemetry export.</span> |
| CopilotOtelOutfile<br>setting(chat.agentHost.otel.outfile)<br>setting(github.copilot.chat.otel.outfile) | <span data-min-version="1.127">Controls the enterprise-managed file export destination for Copilot OpenTelemetry and prevents local file export when an enterprise OTLP destination is configured.</span> |
| CopilotOtelResourceAttributes<br>setting(github.copilot.chat.otel.resourceAttributes) | <span data-min-version="1.127">Controls the enterprise-managed OTel resource attributes for Copilot OpenTelemetry export.</span> |
| CopilotOtelServiceName<br>setting(github.copilot.chat.otel.serviceName) | <span data-min-version="1.127">Controls the enterprise-managed OTel service.name resource attribute for Copilot OpenTelemetry export.</span> |
