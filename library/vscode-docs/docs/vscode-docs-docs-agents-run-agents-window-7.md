---
title: "Use the Agents window: Start a quick chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Start a quick chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-8.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Start a quick chat.

## Start a quick chat

Quick chats aren't scoped to a project. Use one for a question or task that doesn't need a workspace. They appear in the Chats group at the top of the sessions list.

1. Select + on the Chats header (kb(sessionsView.newQuickChat)) or run New Quick Chat from the Command Palette.

Screenshot showing the quick chats group in the Agents window, with the + button highlighted.

1. Choose an available harness, enter your prompt, and submit it.

Quick chats also support nested sessions, where available. With No Workspace selected, each nested session uses its own temporary folder.

#### Continue a quick chat in a workspace

If a quick chat becomes project-specific, continue it in a local workspace without losing its conversation history.

> [!NOTE]
> This is supported for Copilot and Codex harness quick chats. For Codex, use Interactive mode. Worktree isolation requires a local Git repository with at least one commit.

1. Ask the agent to continue in a specific local folder.
1. Confirm the folder and choose whether to edit it directly or use a worktree.
1. Review and approve the Set Workspace confirmation and any Workspace Trust prompt.

After setup, the chat moves to the workspace's group and the agent continues your request. For chats that already have a workspace, see [Move a chat to another folder or worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Open without GitHub sign-in (Experimental)

On desktop, you can run sessions using supported provider credentials instead of a GitHub sign-in:

* Follow the [Claude BYOK setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) for a supported API key or provider configuration.
* Follow the [Codex setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) to use a ChatGPT sign-in.
* Configure a [supported BYOK model](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) for the Agents window.

> [!NOTE]
> Claude and Codex harnesses are disabled when [enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Separate credentials don't override that restriction. Existing sessions aren't deleted. Contact the IT team that deployed the settings to discuss access.

If no provider is configured, select Add Models or Sign In in the window. Models and operations that require GitHub authentication prompt you when needed. The browser-based Agents window requires GitHub sign-in.

## Run in another environment

For a GitHub repository, select Work in Repository in the workspace picker. To work on another machine, select SSH or Dev Tunnels from the environment picker and follow the [remote session setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md).

For managed compute that runs independently of your local machine, [start a cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions). To return to its work later, [reopen the existing session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md).

You can also [use the browser-based Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) to access remote sessions from another device.
