---
title: "Customize agents for your workflow: Agent Customizations editor"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow: Agent Customizations editor."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-3.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow: Agent Customizations editor.

## Agent Customizations editor

The Agent Customizations editor brings discovery, authoring, and management into one place:

* Discover reusable skills, plugins, and integrations through the Customization Marketplace (Preview).
* Inspect customizations by type and source to see what is available.
* Create and edit instructions, skills, custom agents, and supported configurations using inline editors and forms.
* Manage availability with the enablement and tool-selection controls supported by the selected harness.

Available actions depend on the customization type, source, and harness. Some entries are read-only.

The editor shows customizations for the selected session, not a combined list for all sessions. Switching sessions can change what appears because the harness, workspace, or execution environment differs. You can see the active harness in the editor's title bar.

The editor can also list disabled items. A listed customization isn't necessarily used in every request: verify it with a representative task.

Screenshot showing the Customizations sidebar action and the Agent Customizations editor.

To open the Agent Customizations editor:

1. Select a session and harness for which you want to configure customizations.

1. Open the Agent Customizations editor:

    * Agents window: select Customizations in the left sidebar.

    * Chat view: select Open Customizations in the title bar, or run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)).

1. Use the tabs in the editor to navigate between different customization types, such as skills, custom agents, hooks, and MCP servers.

    The experimental Extensions section also lets you [install and manage extensions in the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md).

For remote hosts and Dev Containers, see Manage customizations for remote sessions.

## Agent Customizations editor (cont. 1)

> [!IMPORTANT]
> If the Agent Customizations editor shows Migrations feature(user-customization-migration), Copilot cannot use one or more customizations in their current location or format. Select Migrations to review the required work, and follow [Migrate Copilot customizations in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) for detailed steps.

## Reuse customizations across harnesses

For new customizations, select the intended session before creating them in the editor. The editor offers locations and configuration fields for that harness.

When reusing existing customizations, check more than the file's presence:

* Location: personal customizations can live in different directories for each harness.
* Format: skills use a shared format, but custom-agent fields and hook configuration can differ.
* Behavior: referenced tools, scripts, and commands must work in the target session's environment.

After adapting a customization, verify it in a session using the target harness.
