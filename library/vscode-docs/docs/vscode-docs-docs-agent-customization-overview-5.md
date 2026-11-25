---
title: "Customize agents for your workflow: Manage existing customizations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow: Manage existing customizations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-6.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow: Manage existing customizations.

## Manage existing customizations

Use the Agent Customizations editor to find and update customizations for the selected session's context. Select the intended session and check its harness, workspace, and host before editing:

1. Open the Agent Customizations editor and select the customization type.

1. Use the search box to find the customization.

1. Select the customization to open its details.

1. If the customization is editable, update its form or file and save your changes. For a read-only customization, use the available action to open the source file.

The available actions depend on the customization type and its source. Use the inline actions or context menu to access supported operations, such as revealing an editable file in your operating system or deleting it. Check what the change affects before editing a shared file or changing enablement. Manage plugin-provided customizations from the Plugins section.

## Understand what a change affects

Changes made from one session's editor aren't necessarily limited to that session:

| Action | What changes |
|--------|--------------|
| Edit a workspace instruction or skill | The project file changes. Other sessions that read that file can use the updated content. Sharing the file through source control also shares the change with contributors. |
| Disable an MCP server for one session | The server is unavailable to that session without deleting its configuration or changing the shared server definition. |
| Change a client-tool selection | The selection persists for that harness across windows and profiles, rather than only for the current request. For remote sessions, selections are stored separately for each remote host and harness. |

Available global, workspace, or session enablement actions depend on the customization type and harness. Check the action's scope before applying it. A global action isn't confined to the selected session, even when the customization is stored in the workspace.

For detailed controls, see [plugin enablement](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), [MCP server enablement](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md), and [tool availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Troubleshoot customization issues

Use the verification result to choose your next action:

| Symptom | What to check |
|---------|---------------|
| Different customizations appear when I switch sessions | The editor follows the selected session, not all open sessions. Compare the sessions' harnesses, workspaces, and execution hosts. Switching sessions doesn't remove customizations from the previous one. |
| The customization isn't listed | Confirm the selected session, harness, workspace, and host. Check the file name and supported location. For remote sessions, check whether the customization comes from the remote host or connected client. |
| A marketplace-installed skill shows Missing files | Repair the installation to restore missing files without replacing your edits. |
| The customization has validation errors | Correct the reported file or configuration errors. |
| It's discovered but isn't included or invoked | Check that it is enabled in the relevant scope, then check activation conditions against the current file or task. Invoke an on-demand customization explicitly when supported. |
| It's included but doesn't improve the result | Resolve conflicting guidance, make vague rules more specific, and repeat the task in a fresh chat. |

For hooks, also verify the script's event inputs and outputs. Hooks in user folders, settings, repositories, custom agents, and plugins can require [manual migration to the shared Copilot runtime](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md), even when the file is discovered.

If the issue continues, follow [customization diagnostics and agent troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).
