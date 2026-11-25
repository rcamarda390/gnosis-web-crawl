---
title: "Agent plugins in VS Code: Update plugins"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code: Update plugins."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-7.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code: Update plugins.

## Update plugins

In the Agent Customizations editor, select Plugins, then select Check for and Apply Updates (the refresh icon) next to an installed-plugin group. Alternatively, run Chat: Update Plugins from the Command Palette.

Updating pulls down changes from cloned marketplace repositories and checks for new versions of externally sourced plugins.

Plugins can also update automatically when setting(extensions.autoUpdate) is enabled. Plugins sourced from npm or PyPI never update automatically. Use the update action in the Agent Customizations editor and review the confirmation prompt before the install command runs.

Consider this update behavior when deciding whether to trust a plugin. Review changes to its bundled tools, hooks, and setup requirements when adopting an update. Disable a plugin you no longer trust rather than leaving its components available.

## Workspace plugin recommendations

Projects can recommend plugins for team members by configuring plugin settings in the workspace settings (.claude/settings.json or .github/copilot/settings.json).

In the Local harness feature(local-harness), VS Code shows a notification the first time a chat message is sent. To browse and install plugins from the project's marketplaces, open the Agent Customizations editor and select Browse, or select Plugins > Browse Marketplace if the unified Browse experience is unavailable.

In the Copilot harness, .github/copilot/settings.json supplies repository plugin and marketplace defaults. Workspace enablement changes made in the Agent Customizations editor update enabledPlugins in that file. They aren't private preferences, so review them before sharing the configuration. Enterprise-managed settings take precedence over repository defaults and your choices.

For the configuration fields, naming rules, and a complete example, see [workspace plugin settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md). Review a recommended plugin before enabling it, just as you would a plugin you discover yourself.

## Manage plugins with slash commands

As an alternative to the Agent Customizations editor, enter /plugin  in a Copilot harness session to view completions for plugin and marketplace operations. Use the interface where you installed the plugin, because its inventory is separate from the editor's. For the command catalog and limitations, see [plugin management commands](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

## Cross-tool compatibility

[Agent Plugins](https://agent-plugins.org/) is an open standard for packaging skills and MCP servers across compatible clients, including GitHub Copilot in VS Code, GitHub Copilot CLI, and the GitHub Copilot app. Other components, such as custom agents, slash commands, rules, hooks, and automation templates, can be client-specific.

VS Code also supports existing Copilot, Claude, and legacy OpenPlugin formats. Support for a package format doesn't guarantee that every component works in every harness or client. Check the plugin's requirements. For file layouts and client-specific namespaces, see the [plugin authoring compatibility reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).
