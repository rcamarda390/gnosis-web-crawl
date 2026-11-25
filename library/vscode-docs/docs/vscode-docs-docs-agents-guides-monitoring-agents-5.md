---
title: "Monitor agent usage with OpenTelemetry: VS Code settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: VS Code settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-6.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: VS Code settings.

## VS Code settings

Open Settings (kb(workbench.action.openSettings)) and search for copilot otel:

| Setting | Type | Default | Description |
|---|---|---|---|
| setting(github.copilot.chat.otel.enabled) | boolean | false | Enable OTel emission |
| setting(github.copilot.chat.otel.exporterType) | string | "otlp-http" | otlp-http, otlp-grpc, console, or file |
| setting(github.copilot.chat.otel.otlpEndpoint) | string | "http://localhost:4318" | OTLP collector endpoint |
| setting(github.copilot.chat.otel.captureContent) | boolean | false | Capture full prompt and response content |
| setting(github.copilot.chat.otel.captureIdentity) | boolean | false | Capture the authenticated account name, operating system username, and machine hostname for Local harness feature(local-harness) sessions |
| setting(github.copilot.chat.otel.maxAttributeSizeChars) | integer | 0 | Maximum characters per content attribute (prompts, tool args, tool results). 0 disables truncation. Set a positive value to match your backend's per-attribute size limit. |
| setting(github.copilot.chat.otel.outfile) | string | "" | File path for JSON-lines output |
| setting(github.copilot.chat.otel.dbSpanExporter.enabled) | boolean | false | Persist OTel spans to a local SQLite database for the Chat: Export Agent Traces DB command. Implicitly enables OTel. |

## Environment variables

Environment variables always take precedence over VS Code settings. When your organization mandates OTel configuration through Copilot managed settings, those managed values override user settings. In the Copilot Chat extension, OTel environment variables can still override managed values.

| Variable | Default | Description |
|---|---|---|
| COPILOT_OTEL_ENABLED | false | Enable OTel. Also enabled when OTEL_EXPORTER_OTLP_ENDPOINT is set. |
| COPILOT_OTEL_ENDPOINT | | OTLP endpoint URL (takes precedence over OTEL_EXPORTER_OTLP_ENDPOINT) |
| OTEL_EXPORTER_OTLP_ENDPOINT | | Standard OTel OTLP endpoint URL |
| OTEL_EXPORTER_OTLP_PROTOCOL | http/protobuf | OTLP protocol. Only grpc changes behavior. |
| COPILOT_OTEL_PROTOCOL | | Override OTLP protocol (grpc or http). Takes precedence over OTEL_EXPORTER_OTLP_PROTOCOL. |
| OTEL_SERVICE_NAME | copilot-chat | Service name in resource attributes |
| OTEL_RESOURCE_ATTRIBUTES | | Extra resource attributes (key1=val1,key2=val2) |
| COPILOT_OTEL_CAPTURE_CONTENT | false | Capture full prompt and response content |
| COPILOT_OTEL_CAPTURE_IDENTITY | false | Capture developer and machine identity for Local harness feature(local-harness) sessions |
| COPILOT_OTEL_MAX_ATTRIBUTE_SIZE_CHARS | 0 | Override the max character size for content attributes. 0 disables truncation. Takes precedence over the maxAttributeSizeChars setting. |
| COPILOT_OTEL_LOG_LEVEL | info | Minimum log level: trace, debug, info, warn, or error. |
| COPILOT_OTEL_FILE_EXPORTER_PATH | | Write all signals to this file as JSON lines. |
| COPILOT_OTEL_HTTP_INSTRUMENTATION | false | Enable HTTP-level OTel instrumentation. |
| OTEL_EXPORTER_OTLP_HEADERS | | Static HTTP headers for the collector. For managed Agent Host sessions, see dynamic headers. |

## Commands

When setting(github.copilot.chat.otel.dbSpanExporter.enabled) is true, Copilot Chat persists OTel spans to a local SQLite database. This is useful for offline inspection or sharing trace data without running an OTLP backend.

| Command | Description |
|---|---|
| Chat: Export Agent Traces DB (github.copilot.chat.otel.exportAgentTracesDB) | Export the local SQLite span database to a .db file. Only available when the dbSpanExporter.enabled setting is true. |
