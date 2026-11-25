---
title: "Use tools with agents: Add extension tools for the Copilot harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use tools with agents: Add extension tools for the Copilot harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-4.md
---

# Use tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use tools with agents: Add extension tools for the Copilot harness.

## Add extension tools for the Copilot harness

An extension must be installed and enabled in the window that provides its tools. You can then control which tools the agent can use from the Tools tab. Enabling an extension, making its tools available, and approving a tool call are separate decisions.

{% tabs id="extension-tool-setup" %}
{% tab label="Editor window" %}

1. Open the Agent Customizations editor's Tools tab and select Browse Extensions.

1. Search for an extension and review its description and contributed tools.

1. Select Install. If the extension is already installed, make sure it's enabled.

{% /tab %}
{% tab label="Agents window (Experimental)" %}

1. Select Customizations in the sidebar, then Extensions. If Extensions isn't visible, turn on setting(extensions.experimental.agentsWindowManagement) in User settings.

1. Find an extension that contributes the tools you need. Select Install for a Marketplace result, or turn on an installed extension.

1. Review any compatibility warnings. If prompted, select Restart Extensions or Reload Window to apply the change.

Extension enablement in the Agents window is separate from the editor window. Extensions must be installed in your default VS Code profile. See [Agents window extension support](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md) for compatibility and profile details.

{% /tab %}
{% /tabs %}

After installing and enabling the extension, return to your Copilot session, open Customizations > Tools, and check that the extension's tool group is enabled. Ask the agent to use one of the capabilities described by the extension.

If the group is missing, confirm that the extension contributes agent tools, is enabled in the window you're using, and has finished any required reload. Keep that window connected while the agent uses its tools.

## Add extension tools for the Copilot harness (cont. 1)

> [!CAUTION]
> Uninstalling an extension removes all its contributions, not only its tools. Uninstalling from the Agents window also removes it from the VS Code installation. To stop the agent from using a tool without removing the extension, deselect the tool instead.

To build your own tools, use the [Language Model Tools API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) or [create an MCP server](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview.md).

## Run terminal commands

Copilot sessions use the built-in shell tool to install dependencies, run builds, and execute tests. Commands run in the session's environment: on your machine for a local session, or on the remote machine for a [remote agent session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). Inspect the command and its output in the chat conversation to check the result.

To change when a command prompts or reuse a saved approval, see [terminal command approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). To limit what a command can access, configure [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). Approving a command doesn't expand its sandbox access.

The integrated-terminal controls described later apply to the Local harness and compatible integrated-terminal tools, not the default Copilot shell.

<details>
<summary id="configure-shell-initialization">Load your shell profile for agent commands</summary>

feature(agent-host-shell-initialization)

If a command depends on your shell profile, turn on setting(chat.agentHost.shellTool.initScript.enabled) in User settings. For Copilot sessions on your machine using the default shell, this loads ~/.bashrc on macOS and Linux or your PowerShell profiles on Windows before each command.

With [Python Environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) installed and setting(python-envs.terminal.autoActivationType) set to shellStartup, the selected workspace environment is also activated.

This setting doesn't apply to remote sessions or the Agent Host custom terminal tool.

</details>
