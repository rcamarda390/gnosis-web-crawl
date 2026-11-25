---
title: "Agent plugins in VS Code: Configure plugin marketplaces"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code: Configure plugin marketplaces."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-6.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code: Configure plugin marketplaces.

## Configure plugin marketplaces

A plugin marketplace is a Git repository containing a catalog of plugin definitions. Add community or organization marketplaces in the Agent Customizations editor, or configure their sources in Settings.

Adding a marketplace makes its plugins available to browse. It does not install or enable them.

### Manage marketplaces in the Customizations editor (Preview)

1. Open the Agent Customizations editor and select Browse.
1. Open the source menu and select Configure Marketplaces.
1. Select Add Marketplace and enter a GitHub repository, Git repository URL, or local repository URI. Only add marketplaces you trust.
1. Return to Browse and select the added marketplace from the source menu to browse its plugins.

To manage an existing marketplace, select it in Configure Marketplaces. Available actions depend on the selected harness and include Browse, Refresh Marketplace, Open Folder, and Remove Marketplace. Use Back to return to the marketplace list.

Organization-managed marketplaces can't be removed, and some harnesses also protect built-in marketplaces. If prompted to Remove Marketplace and Plugins, review which plugins will be uninstalled before confirming.

### Configure marketplaces in Settings

You can discover plugins from marketplaces such as [copilot-plugins](https://github.com/github/copilot-plugins) and [awesome-copilot](https://github.com/github/awesome-copilot/). To configure additional marketplaces in Settings, use setting(chat.plugins.marketplaces) (Experimental). See [marketplace source formats and revision selection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) for syntax and examples.

> [!NOTE]
> Enterprise admins can centrally control which plugins and marketplaces are available to developers. For more information, see [Manage agent plugins and marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Use local plugins

To install a plugin from a local folder, use Install a plugin from source in the Agent Customizations editor.

If you're developing a plugin or need to register an existing directory without installing it, follow [local plugin registration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) with the Experimental setting(chat.pluginLocations) setting.

## Use plugins in remote windows

You can use plugins stored on a remote machine when you work with Remote - SSH, WSL, Dev Containers, or Remote - Tunnels. The Copilot harness runs in the remote environment, where it loads the plugin's custom agents, skills, and hooks.

In the connected window, use the Agent Customizations editor's Plugins page to view and manage installed plugins.

To register an existing plugin directory on the remote machine without installing a copy:

1. Run Preferences: Open Remote Settings (JSON) from the Command Palette in the remote window.

1. Add setting(chat.pluginLocations) (Experimental) with the plugin's path on the remote filesystem. For the configuration syntax, see [local plugin registration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

1. Start a new chat with the Copilot harness and verify the plugin's components.

Hooks run on the remote machine or inside the container. Install their required runtimes and tools, such as Node.js, there rather than only on your local computer.
