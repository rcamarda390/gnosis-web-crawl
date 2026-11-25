---
title: "Customize agents for your workflow: Create a customization"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow: Create a customization."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-5.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow: Create a customization.

## Create a customization

For file-based customizations, use the editor to create a file at user or workspace scope:

1. Select the intended session and confirm its harness, workspace, and execution environment. Open the Agent Customizations editor and select a customization type.

1. Select the + button next to User or Workspace for your chosen scope.

1. Enter a name and choose a storage location when prompted.

1. Edit the customization in the inline editor, which provides syntax highlighting and validation.

1. Review and save the customization.

You can also run the Chat: New \<customization-type\> command from the Command Palette (kb(workbench.action.showCommands)). The command creates the corresponding file in a supported location for that customization type.

To add an MCP server manually, select MCP Servers, select Add Server (+) in the User or Workspace group, and follow the guided flow. For detailed steps, see [Add MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). To update an existing connection, see [Edit an MCP server configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

Creating or saving a file doesn't establish that the agent uses it. Verify the customization before relying on it or sharing it with your team.

### Choose a customization scope

When installing or creating a customization, choose a supported destination:

* User: use it across your workspaces without committing it to the project.

* Workspace: store it with the project so contributors can share it through source control.

The available destinations depend on the customization type and harness. Follow the individual customization guide for supported locations. For centrally managed configuration and company-shared packages, see [personal and shared customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).

## Verify a customization

Repeat your representative task in a fresh chat with the intended harness, workspace, and execution host. For remote sessions, connect from the client you intend to use so its contributions are included. Don't repeat the customization's rules in the test prompt. Check these three stages separately:

1. Discovery: open the Agent Customizations editor and confirm that the customization is listed without validation errors.

1. Inclusion or invocation: check whether the request uses the customization. For instructions and skills, inspect the response's References section, where available, or [Agent Debug Logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md). For tools and hooks, inspect the corresponding tool activity or execution logs.

1. Effectiveness: review the changes, commands, and results against the outcome you defined. Inclusion doesn't guarantee that the agent follows the guidance.

For example, if project instructions specify the correct test command, ask the agent to make a small code change without restating that command. Confirm that it runs the expected tests and reports their results.

If a stage fails, troubleshoot that stage before adding more guidance. Once the customization meets your goal, review it before sharing it.
