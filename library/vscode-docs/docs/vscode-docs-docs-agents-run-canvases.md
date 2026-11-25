---
title: "Use canvases with agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/canvases.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use canvases with agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases-2.md
---

# Use canvases with agents

> Source: https://code.visualstudio.com/docs/agents/run/canvases.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use canvases with agents.

Canvases are interactive visual surfaces that you and an agent use together in Visual Studio Code. For example, plan work on a Kanban board, inspect a diagram that the agent updates, or adjust controls whose values flow back to the agent. You interact directly with the canvas instead of describing every change in chat.

Every canvas is provided by a canvas extension. This guide shows you how to find a canvas, open it in a Copilot session, and manage its extension.

Screenshot showing a Kanban canvas with tasks and columns beside an agent conversation.

## Prerequisites

Canvases currently require an agent session and can't be opened independently of one.

Canvases work in VS Code in sessions that use the Copilot harness. For sessions hosted on your machine, you can use them in both the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). The Agents window also supports canvases in separate chat windows and on remote agent hosts.

1. Turn on setting(chat.canvases.enabled).

1. Start a new session and [select the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Changes to the canvas setting apply to newly created sessions.

1. Send your first message to initialize the session before opening the canvas menus or managing canvas extensions.

> [!NOTE]
> Canvases aren't supported in Claude, Codex, Local harness sessions feature(local-harness), or in browser clients.

### Use canvases on a remote agent host

In the Agents window, you can open canvases hosted by a connected remote Agent Host:

1. Turn on setting(chat.canvases.enabled) and setting(workbench.browser.enableRemoteProxy) in VS Code.
1. [Connect to the remote host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), start a new Copilot harness session, and send a message.
1. Ask the agent to open a canvas provided by an extension available on that host.

The canvas connects through the remote host. For related browser behavior, see [test apps on remote agent hosts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md).

## Get a canvas

Install an existing canvas extension or create one for your project.

### Install a canvas extension

Agent plugins can include canvas extensions. To find one in VS Code:

1. With your Copilot session active, open the Agent Customizations editor. Run Chat: Open Customizations from the Command Palette, or select Customizations in the Agents window sidebar.

1. Select Browse, then select Canvases to filter the results.

    The filter lists plugins whose metadata identifies them as canvas providers. These plugins also appear under Plugins.

1. Select a plugin, review its publisher and contents, and select Install.

For marketplace configuration and plugin trust prompts, see [Install an agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).

You can also use compatible canvas extensions from plugins installed through the GitHub Copilot app.

### Create a canvas for your project

When the /create-canvas skill is available in your session, enter /create-canvas in chat and describe the interface you need. The skill creates a workspace canvas extension and opens its canvas.

For example:

```prompt
/create-canvas Create a Kanban board for this project with Backlog, In progress, and Done columns.
```
