---
title: "Use the Agents window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-2.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window.

The Agents window provides an agent-first interface in Visual Studio Code for delegating and coordinating tasks across projects. Run independent tasks in parallel, monitor their progress, and review results in one place. Use [chat in the editor](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) when you want to collaborate with an agent alongside the code you're editing or debugging.

This guide follows the workflow from choosing where an agent makes changes to monitoring, validating, and integrating its work. Start with one task, then add independent tasks as needed. If you're new to agent-assisted coding, first complete the [agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with agents">
Follow a hands-on tutorial to build an app with AI agents in VS Code.

* [Start agentic coding tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md)

</div>

## Open the Agents window

Select Open in Agents in the VS Code title bar, or run Chat: Open Agents window from the Command Palette (kb(workbench.action.showCommands)). The window opens alongside your main editor window.

If you're already signed in to GitHub in VS Code, you'll also be signed in when the Agents window opens. From the command line, use code --agents.

## Agents window interface overview

The Agents window separates managing work across projects from working on an individual task. Use the Primary Side Bar to organize sessions and access automations and customizations, the central session area to collaborate with agents, and the Secondary Side Bar to inspect and validate the active session's work.

| Area | What you use it for |
|------|--------------------|
| Primary Side Bar | Start and switch between sessions across projects. Open Automations to manage automated tasks, or Customizations to configure your agents and workflows. |
| Session area | Send prompts, answer questions, review responses, and direct the agent. Arrange multiple sessions side by side to monitor parallel work. |
| Secondary Side Bar | Use Files to browse the workspace, Changes to review edits, Search to find code, and Browser to inspect an application. Canvases, when available, provide interactive content from the agent. |

The available tools depend on the session and enabled features.

Screenshot showing the Agents window interface, with the sessions list, customizations action, chat area, changes panel, and files panel numbered.

### Understand the active session

Selecting a session makes it the active session and determines which project and conversation the session tools apply to. When several session panes are visible, select a pane to make it active. The active session is highlighted in the sessions list.

Before you send feedback or run a command, confirm which session is active. Terminal commands and tasks run in that session's folder or worktree, and browser tabs belong to the session where you open them.

Quick chats have no project workspace, so they don't show workspace-specific files and changes.
