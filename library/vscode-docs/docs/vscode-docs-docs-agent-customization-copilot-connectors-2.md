---
title: "Connect services with Copilot connectors in VS Code: Disconnect a service"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/copilot-connectors.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Connect services with Copilot connectors in VS Code: Disconnect a service."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md
---

# Connect services with Copilot connectors in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/copilot-connectors.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect services with Copilot connectors in VS Code: Disconnect a service.

## Disconnect a service

Connected services appear in MCP Servers with a Connector: &lt;name&gt; label. Their connections are managed by GitHub, not by a local MCP configuration file.

1. With the Copilot harness selected, run Chat: Open Customizations and select MCP Servers.

1. Find the connector's row and open its ellipsis (...) menu.

1. Select Disconnect and wait for the operation to complete.

Disconnect removes the GitHub-managed connection for your signed-in account, not just a workspace configuration. Supported clients signed in with that account share the connection state.

The connector's row disappears, and its tools are no longer available to the Copilot session. Use Disconnect, not Uninstall or a configuration-file edit, to remove a connector.

To use the service again, connect it from the Agent Customizations editor.

## Troubleshoot a connection

| What you observe | Next step |
|------------------|-----------|
| Connectors don't appear in Browse | Check that the Copilot harness is selected, both discovery settings are on, and your account and administrator policies permit access. |
| The status stays at Connecting | Select Cancel, then select Connect and complete authorization in the browser. |
| Service sign-in fails or access is denied | Review the requested permissions and check whether a service administrator needs to approve MCP access before retrying. |
| The connector is connected, but no tool is called | Check that the session uses the Copilot harness, name the service explicitly in your prompt, and inspect the tool call. See [tool availability and invocation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md). |

## Related resources

* [Browse available connectors](https://github.com/copilot/customize).
* [GitHub-managed MCP servers](https://docs.github.com/copilot/concepts/customizations/copilot-connectors).
