---
title: "Manage AI settings in enterprise environments: Configure agent network filtering"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Configure agent network filtering."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-12.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-14.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Configure agent network filtering.

## Configure agent network filtering

Set ChatAgentNetworkFilter to true to restrict network access according to the allowed and denied domain policies.

Use ChatAgentAllowedNetworkDomains for permitted domain patterns and ChatAgentDeniedNetworkDomains for blocked patterns. Denied domains take precedence.

In Local harness feature(local-harness) sessions, network filtering applies to the fetch tool and Integrated Browser. In Copilot harness sessions, these policies also apply to the Integrated Browser.

When the ChatAgentNetworkFilter policy is true and the ChatAgentAllowedNetworkDomains policy contains permitted domains, Copilot harness sessions block the runtime's web fetch tool from accessing domains outside that list, even with Allow all selected. This restriction does not require sandboxing.

Terminal coverage depends on the selected harness, platform, and sandbox configuration. See [Configure sandbox network access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).

Restart VS Code after you change network filtering settings so new Integrated Browser sessions use the updated policy.

## Configure telemetry export with OpenTelemetry

Use the CopilotOtel* policies to control [OpenTelemetry](https://opentelemetry.io/) export for Copilot in VS Code. These policies cover export enablement, the collector endpoint and protocol, content and identity capture, the service name, resource attributes, and exporter headers.

For the complete list of policies and the settings they control, see the [enterprise policy reference](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

## Use GitHub organization and enterprise settings

GitHub-hosted controls apply through the signed-in account and GitHub services. They are not VS Code device policies.

Use GitHub organization and enterprise settings to manage Copilot access, available models and features, content exclusions, and other service-side policies. See [Manage Copilot for your enterprise](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise).

To restrict the unified marketplace and Copilot connectors, turn off Editor preview features. This forces setting(chat.customizations.marketplace.enabled) and setting(chat.customizations.copilotConnectors.enabled) off, even though both default to true. Developers can't override this restriction in Settings. Other eligibility requirements and managed restrictions still apply when preview features are permitted.

## Understand MCP registry policy refresh failures

GitHub organization and enterprise policies can restrict MCP access to servers in the configured registry. Starting with VS Code 1.145, a temporary network or service failure while refreshing that policy does not remove a previously received restriction. VS Code retains the last known registry URL and access restriction.

A response confirming that no registry applies removes the cached registry restriction. Signing out or switching accounts also clears it.

> [!IMPORTANT]
> Retaining a cached policy is not a startup enforcement guarantee. If no registry policy is cached and the first fetch fails, registry policy alone does not restrict MCP access. For restrictions that must apply independently of a successful GitHub policy fetch, configure the ChatMCP [device policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

This refresh behavior applies to editor-managed MCP servers. It is separate from managed allowlist precedence and does not describe enforcement for Agent Host-owned servers.

## Configure organization-level custom instructions

Organization administrators create custom instructions on GitHub. When setting(github.copilot.chat.organizationInstructions.enabled) is true, supported Copilot sessions in VS Code include organization instructions that the signed-in account can access.

Learn how to [add custom instructions for your organization](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-organization-instructions).
