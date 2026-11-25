---
title: "Connect services with Copilot connectors in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/copilot-connectors.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Connect services with Copilot connectors in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors-2.md
---

# Connect services with Copilot connectors in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/copilot-connectors.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect services with Copilot connectors in VS Code.

Bring context from services such as Slack, Notion, and Microsoft Learn into your agent sessions with Copilot connectors, also called GitHub-managed MCP servers. Connect a supported service without installing a local server, writing MCP configuration, or managing credentials.

Connect a service once and reuse the connection across supported Copilot clients signed in with the same account. GitHub manages the connection and stored authorization. You might need to authorize again if access expires, is revoked, or changes under your service's policies.

If the service you need isn't available as a connector, [add an MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) using the publisher's URL or launch command instead. With a manually configured server, you manage its configuration, authentication, and updates.

## Before you start

* Sign in to VS Code with your GitHub.com account. Connectors are available on all GitHub Copilot plans.
* Select Copilot in the Session Target dropdown. Connectors provide tools to the [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), not Local harness sessions feature(local-harness).

Marketplace discovery and connectors are enabled by default with setting(chat.customizations.marketplace.enabled) and setting(chat.customizations.copilotConnectors.enabled).

For Business and Enterprise plans, an administrator must turn on the Editor preview features policy. When that policy is off, both settings are forced off. Some services also require approval from a service administrator, such as allowing Slack MCP access. Your organization's MCP access restrictions also apply. See [administration guidance for connectors](https://docs.github.com/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist#allowing-copilot-connectors).

## Connect a service

Connectors are a source in the [Customization Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md). Unlike installing a skill or plugin, connecting a service authorizes access to its tools rather than installing customization files.

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) and select Browse.

1. Choose Copilot Connectors in the source menu, or search for a service by name.

1. Open the connector's details and select Connect.

1. Review the requested permissions and complete authorization in your browser, including service sign-in when required.

1. Wait for the status to show Connected.

While authorization is pending, select Cancel to stop connecting. You can select Connect again to retry.

## Use a connected service

Return to your Copilot session and ask a question that needs information from the service. Copilot uses connected services' tools when they're relevant to your request.

For example, after connecting Microsoft Learn Docs, enter:

```prompt
Use the Microsoft Learn Docs connector to find the official documentation for the Kusto Query Language where operator. Summarize its syntax and link to the documentation.
```

Review tool approval requests before accepting them. Expand the tool call in the conversation to check that the agent used the connected service and received a result. A plausible answer alone doesn't confirm that the connector was used.

For the example, check that the result links to Microsoft Learn and describes the Kusto where operator, not a similarly named operator in another language. The answer should reflect the returned documentation.

Start a fresh Copilot session with the same account and repeat the request without reconnecting. Confirm both the tool call and its useful result. This checks that the saved connection works beyond the session in which you authorized it.
