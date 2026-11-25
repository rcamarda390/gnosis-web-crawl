---
title: "Monitor agent usage with OpenTelemetry: Export managed telemetry to a file (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Export managed telemetry to a file (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-8.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Export managed telemetry to a file (cont. 1).

## Export managed telemetry to a file (cont. 1)

> [!IMPORTANT]
> A managed filePath takes precedence over collector configuration. While it is configured, Agent Host telemetry goes to the file instead of the collector, and dynamic headers do not apply. Include the file configuration in the [highest-precedence managed telemetry block](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

To remove the managed file destination, remove telemetry.filePath from the effective managed configuration. After the change is applied, another configured collector or personal Agent Host exporter can become effective again. Removing filePath stops all export only when no other exporter is configured. To turn off Agent Host OTel export through managed settings, set telemetry.enabled to false.

## Configure dynamic headers

Starting with VS Code 1.143, administrators can configure telemetry.headersProvider for Copilot Agent Host sessions to generate and refresh HTTP headers for OTLP export. The Agent Host runs a helper executable to obtain header values, so developers don't need to update them manually. Use these headers to supply collector-specific metadata, route telemetry, or authenticate with the collector.

Configure the provider through Copilot enterprise-managed settings, not your editor settings JSON. For example, deploy the following telemetry block in managed-settings.json:

```json
{
    "telemetry": {
        "enabled": true,
        "endpoint": "https://<collector-host>:4318",
        "protocol": "http/protobuf",
        "captureContent": false,
        "capture": {
            "identity": false
        },
        "headers": {
            "x-organization": "<organization-id>"
        },
        "headersProvider": {
            "path": "<absolute-path-to-header-helper>",
            "args": [],
            "refreshIntervalMs": 1740000
        }
    }
}
```

Replace the endpoint, organization ID, and helper path with your deployment values. Install the helper and its dependencies on the machine where the Agent Host runs. For remote sessions, the executable and paths must exist on the remote host.

The helper runs from the execution host's home directory, with the arguments in args passed without shell evaluation. It must finish within 30 seconds and write a JSON object with string values to standard output:

```json
{
    "x-team": "platform",
    "x-environment": "production"
}
```

The helper can also return an Authorization header when the collector requires authentication.

The provider refreshes headers every 29 minutes by default. Set refreshIntervalMs to match how often your header values need to be refreshed. Returning {} clears dynamic headers. If a refresh fails, exports that require dynamic headers are blocked until the provider refreshes successfully.

## Configure dynamic headers (cont. 1)

Headers returned by the provider take precedence over managed static telemetry.headers values with the same name. Nonconflicting static headers remain in the request. Managed headers also take precedence over user-provided headers.

The provider requires an endpoint in the same telemetry block and supports HTTP OTLP export with http/protobuf or http/json, not gRPC. Managed export does not require developers to opt in through personal OTel settings.

Higher-precedence managed sources replace the entire telemetry block. Include all required fields in the winning source rather than splitting the endpoint and provider across delivery methods. See [managed-settings delivery precedence](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) and the [header provider reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#dynamic-authentication-headers) for more information.

<a name="trace-structure-for-background-and-claude-agents"></a>
