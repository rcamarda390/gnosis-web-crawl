---
title: "Agent plugins in VS Code: Verify a plugin after installation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code: Verify a plugin after installation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-5.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code: Verify a plugin after installation.

## Verify a plugin after installation

Installing a plugin makes its supported components available; it doesn't guarantee that an agent uses them for every task.

1. In the Agent Customizations editor, select Plugins and confirm that the plugin is listed and enabled for the intended harness and workspace.

1. Review the publisher's setup instructions and complete any required configuration. For bundled MCP servers, check [server controls and connection requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

1. Start a fresh session with the intended harness and workspace. Confirm that the components you need are available. For example, [run one of the plugin's skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) if it appears in the / menu.

1. Try a small task you expect the plugin to help with, then review the agent's actions and result against a concrete outcome. For example, the document-review walkthrough checks that a submitted comment reaches the agent, not just that the skill runs.

If you only need a skill, consider [using or adapting an existing skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) instead of installing a plugin. To change and maintain a plugin, follow the [plugin authoring reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

## Enable or disable plugins

Where offered by the selected harness, you can enable or disable a plugin globally or for a specific workspace. Enablement is separate from where the plugin is installed.

For Copilot harness sessions:

1. Select the intended session. In the Agent Customizations editor, select Plugins. If the controls show Waiting for Session Start, send a message to start the session before changing enablement.

1. For workspace-only changes, open the plugin's actions menu and select Manage Enablement for This Workspace. This creates an override matching the current enabled state and adds a This Workspace badge. Choosing the scope alone doesn't turn the plugin on or off.

1. Use the plugin's switch to enable or disable it. With a workspace override, the switch changes that workspace's state. Without an override, it changes the global state.

To remove the workspace override, select the This Workspace badge or open the plugin's actions menu, and choose Use Global Enablement. The plugin follows its global state again, which can change whether it is enabled.

Workspace overrides are saved in enabledPlugins in .github/copilot/settings.json, relative to the selected chat's working directory. Review this project-file change before committing or sharing it.

Workspace overrides are supported for marketplace-installed plugins, not direct installations. Policy-managed plugins are identified as managed by policy, and their toggles are locked. Other harnesses can offer different enablement controls and scopes.

Global enablement isn't isolated to the active user profile. For remote sessions, check whether the plugin is host-owned or supplied by the connected client before changing it. See [customization context and change scope](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## Enable or disable plugins (cont. 1)

When a plugin is disabled, its skills, agents, hooks, MCP servers, slash commands, and automation templates are no longer available. For example, skills from a disabled plugin do not appear in Chat: Configure Skills, and automation templates do not appear in Templates from Plugins. Disabled plugins appear with a dimmed style in the Agent Customizations editor.

## Uninstall plugins

In the Agent Customizations editor, select Plugins, open the plugin's details, and select Uninstall.

You can't uninstall a plugin required by your organization, including through its bundled skills, prompts, or other customizations.

Plugins installed from an external source (such as npm, PyPI, or an external Git repository) are removed from disk. Plugins that are inlined in a marketplace repository remain on disk but are no longer active.
