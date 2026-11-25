---
title: "Monitor agent usage with OpenTelemetry: Other exporter examples"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Other exporter examples."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-9.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Other exporter examples.

## Other exporter examples

The default exporter is otlp-http. You can switch to otlp-grpc, console, or file to fit your backend or debugging workflow.

OTLP/gRPC:

```json
{
  "github.copilot.chat.otel.enabled": true,
  "github.copilot.chat.otel.exporterType": "otlp-grpc",
  "github.copilot.chat.otel.otlpEndpoint": "http://localhost:4317"
}
```

Console output (quick debugging):

```json
{
  "github.copilot.chat.otel.enabled": true,
  "github.copilot.chat.otel.exporterType": "console"
}
```

File-based output from the Copilot Chat extension (offline or CI):

```json
{
  "github.copilot.chat.otel.enabled": true,
  "github.copilot.chat.otel.exporterType": "file",
  "github.copilot.chat.otel.outfile": "/tmp/copilot-otel.jsonl"
}
```

For organization-managed output from Copilot Agent Host sessions, see Export managed telemetry to a file.

For static HTTP headers, set OTEL_EXPORTER_OTLP_HEADERS. Administrators can also configure managed static headers and, for Copilot Agent Host sessions, dynamic headers.

## Security and privacy

OTel monitoring is off by default. You or your organization must configure monitoring before data is exported. For managed deployments, your organization controls what is collected and where it goes.

| Aspect | Detail |
|---|---|
| Off by default | No OTel data is exported unless you or your organization enables monitoring. |
| No content by default | Prompts, responses, and tool arguments require opt-in with captureContent. |
| No PII in default attributes | Session IDs, model names, and token counts are not personally identifiable. |
| Configured destinations | Data goes to the collector endpoint or file configured by you or your organization. |

## Related content

* [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md)
* [Manage AI settings in enterprise environments](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md)
* [Troubleshoot AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md)
* [Diagnose prompt caching with the Cache Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md)
* [OTel GenAI Semantic Conventions](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/gen-ai/)
* [Inside the LLM Call: GenAI Observability with OpenTelemetry](https://opentelemetry.io/blog/2026/genai-observability/)
* [Aspire Dashboard standalone docs](https://aspire.dev/dashboard/standalone/)
* [Video: Tracing agent sessions with OpenTelemetry and Aspire](https://www.youtube.com/watch?v=JsZ3q8OKsMM)
