---
title: "Monitor agent usage with OpenTelemetry: Manage OTel configuration for your organization"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Manage OTel configuration for your organization."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-7.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Manage OTel configuration for your organization.

## Manage OTel configuration for your organization

Enterprises can mandate OTel export configuration centrally through Copilot enterprise-managed settings, without each developer setting OTEL_* environment variables. Managed telemetry configuration applies to both the Copilot Chat extension and the Agent Host process. In addition to collector export, Copilot Agent Host sessions support a managed file destination.

For delivery methods, configuration fields, client support, and precedence, see [telemetry in the enterprise-managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#telemetry). For the behavior specific to VS Code, see [Apply managed telemetry in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

For Local harness sessions feature(local-harness), VS Code automatically tries once per editor session to restart the extension hosts when a managed OTel configuration that enables export arrives after Copilot Chat starts. The restart can interrupt other extensions. If the automatic restart can't complete, or for later policy changes, select Reload Window when prompted.

> [!NOTE]
> When a managed telemetry value is configured, it overrides user settings. Managed identity capture also overrides COPILOT_OTEL_CAPTURE_IDENTITY, and managed resource attributes override OTEL_RESOURCE_ATTRIBUTES. Remove other conflicting OTel environment variables from managed devices to ensure that the enterprise configuration takes effect in the Copilot Chat extension.

## Export managed telemetry to a file

Starting with VS Code 1.143, administrators can set telemetry.filePath to save Copilot Agent Host telemetry as JSON Lines (JSONL), without running an OTLP collector or requiring developers to opt in through personal OTel settings. This managed destination is separate from the Copilot Chat extension's file exporter.

For a local Agent Host, add the following telemetry block to the device-wide managed-settings.json file, not your editor settings JSON:

| Platform | Managed settings file |
|---|---|
| macOS | /Library/Application Support/GitHubCopilot/managed-settings.json |
| Linux | /etc/github-copilot/managed-settings.json |
| Windows | %ProgramFiles%\GitHubCopilot\managed-settings.json |

```json
{
    "telemetry": {
        "filePath": "~/copilot-telemetry/copilot-otel.jsonl",
        "captureContent": false,
        "capture": {
            "identity": false
        }
    }
}
```

Choose an absolute or home-relative output path that the Agent Host can write to. Paths refer to the machine that exports the telemetry. The ~/ prefix expands to that machine's user home directory. Environment-variable references such as $HOME or %USERPROFILE% in filePath are not expanded and are rejected.

Setting filePath enables Agent Host OTel export without enabled: true. An explicit managed telemetry.enabled: false takes precedence and turns off export.

After VS Code resolves a managed telemetry change, it restarts the local Agent Host automatically. Start a new Copilot Agent Host session and send a prompt, then check the destination file for spans such as invoke_agent and vscode.agent_host.session.

The exporter creates missing parent directories and appends one span per line. If it cannot resolve the path or write to the file, the Agent Host logs an error without blocking chat. It does not fall back to a collector. Apply your organization's access and retention controls to the exported files.
