---
title: "Agent plugins in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-2.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code.

Agent plugins package related customizations, such as skills, agents, and tool integrations, so you can install them together. For example, a testing plugin can include a test-running skill, review agent, and reporting integration that are intended to work together.

This article shows you how to discover and install a plugin, verify it with a document-review workflow, and manage the installation. To create or package a plugin, see the [agent plugin authoring reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

If you only need a project rule or a single skill, start with an [individual customization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md). Choose a bundle when its components support a workflow you want to adopt together.

> [!NOTE]
> Enable or disable support for agent plugins with the setting(chat.plugins.enabled) setting.

## What plugins provide

Plugins can provide the following customizations. The selected harness and plugin format determine which components are available.

| Capability | Purpose |
|------------|---------|
| [Skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) | Instructions, scripts, and resources for specialized workflows |
| [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) | Tools for interacting with external systems |
| [Canvases](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md) feature(canvases) | Interactive visual surfaces shared by you and the agent in supported Copilot sessions |
| [Custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) | Specialized roles and tool configurations |
| [Custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) | Reusable guidance supplied as plugin rules |
| [Hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) | Commands that run at specific points in the agent's workflow |
| [Automation templates](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) | Starting prompts and schedules to review before creating an automation |
| Slash commands | Commands you can invoke with / in chat |

Installed plugin customizations appear alongside your locally defined ones. For example, skills from a plugin show up in Configure Skills, and MCP servers appear in the MCP server list. Installing an automation template does not start an automation; review and configure it before turning it on.

Check the plugin's supported clients and components before installing. See Cross-tool compatibility for how portable and client-specific components differ.

> [!CAUTION]
> Plugins can include hooks and MCP servers that run code on your machine. Review the plugin contents and publisher before installing, especially for plugins from community marketplaces.

## Discover and install plugins

Use the Agent Customizations editor to browse marketplaces and install plugins. You can also install a plugin directly from a Git repository or local folder. Available plugins and actions depend on the selected [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) and organization policy.

Choose your harness before installing and use the same harness to verify the result. The walkthrough below uses Copilot.

Plugin marketplaces let you reuse workflows published by the community or your organization. If you don't need a bundle, the [Customization Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) also provides discovery for individual skills and MCP servers from supported sources.
