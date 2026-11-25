---
title: "Manage AI settings in enterprise environments: Apply managed telemetry in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Apply managed telemetry in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-8.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Apply managed telemetry in VS Code.

## Apply managed telemetry in VS Code

Managed OpenTelemetry configuration applies to the Copilot Chat extension and the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), the process that runs agent sessions. The extension might offer Reload Window after a configuration change. VS Code restarts the local Agent Host automatically after it resolves a managed telemetry change.

Starting with VS Code 1.143, use telemetry.filePath to save Copilot Agent Host telemetry to a JSONL file without a collector or personal OTel opt-in. The managed file destination takes precedence over collector configuration, unless managed telemetry.enabled is false, which turns off export. See [Export managed telemetry to a file](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md) for configuration, path requirements, and removal behavior.

Starting with VS Code 1.143, use telemetry.headersProvider to generate and refresh HTTP headers for OTLP export from Copilot Agent Host sessions. Headers can supply collector-specific metadata, route telemetry, or authenticate with the collector. Managed export does not require developers to opt in through personal OTel settings. For a configuration example and helper requirements, see [Configure dynamic headers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md).

The highest-precedence delivery source that supplies telemetry owns the entire block. Fields omitted from that source do not inherit values from lower-precedence sources.

Identity capture is off by default and independent of content capture. Review both controls before deployment, and remove conflicting OpenTelemetry environment variables from managed devices. For the configuration schema and supported clients, see [telemetry in the enterprise-managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#telemetry).

## Use VS Code device policies

The following sections describe VS Code device policies, their values, and harness-specific behavior. Deploy them by following [Enterprise policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md), and use the [policy reference](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) to look up policy names and corresponding settings.

> [!IMPORTANT]
> Copilot harness sessions don't enforce every device policy the same way as Local harness feature(local-harness) sessions. The following sections note known differences. Test a policy in the harness that your developers use before you rely on it.

Jump to:

* Control access and feature availability
* Configure models and data handling
* Govern agents and tools
* Configure security and observability

## Restrict AI features to approved GitHub organizations

Set the ChatApprovedAccountOrganizations policy to require developers to sign in with a GitHub account that belongs to an approved organization before AI features are activated.

Provide a JSON array of GitHub organization logins, such as ["contoso", "contoso-research"]. Use ["*"] to allow any signed-in GitHub account.

The policy is fail-closed. AI features remain disabled until account policy data resolves and the signed-in account belongs to an approved organization. Run Developer: Policy Diagnostics to inspect the Account Policy Gate state.
