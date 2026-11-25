---
title: "Manage agent sessions in VS Code: Continue a CLI session in VS Code (Experimental)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Continue a CLI session in VS Code (Experimental)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-4.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Continue a CLI session in VS Code (Experimental).

## Continue a CLI session in VS Code (Experimental)

Move an existing GitHub Copilot CLI conversation from a terminal outside VS Code into the Chat view to continue beside your code without starting over. This workflow requires Copilot CLI 1.0.107 or later and [Copilot harness access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) in VS Code.

1. In your Copilot CLI session, run /settings experimental on to turn on experimental CLI features.

1. Run /code, or /code-insiders for VS Code Insiders.

The CLI exits, and VS Code opens the session in the Chat view of the window for the session's folder, starting the application if needed. The session keeps its conversation history, model, reasoning effort, mode, and permissions, except for permissions that apply only to the CLI process.

> [!NOTE]
> CLI-process-only permissions, such as --allow-tool options or approvals granted for the CLI session, don't carry over. The CLI lists these permissions before handing off.

If another CLI process still has the session open, VS Code asks before opening it. Exit that process first to avoid both applications writing to the same session.

To return to the CLI, run the copilot --resume command that the CLI displays when it hands off.

## Continue on another device or in the cloud

| Where the session runs | How to continue |
|---|---|
| A remote host | Use [GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) or [SSH or dev tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), then open the existing session. The host must remain running and reachable. |
| A managed cloud environment feature(cloud-sessions) | [Reconnect to the existing cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md). Execution stays in the managed environment. |

To move from local work to cloud execution, [start a separate cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md).

For a hands-on walkthrough, [start a task in a cloud session and continue it from a regular terminal with Copilot CLI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial.md) feature(cloud-sessions).

## Start a new or related conversation

Choose a conversation based on whether you need the discussion so far:

| Your goal | Action |
|---|---|
| Continue the same task | Resume the existing conversation. |
| Start related work with fresh context | Create a nested session, where supported. |
| Explore another approach using the discussion so far | Fork the conversation. |
| Ask a question without adding it to the main conversation | Start a side chat, where supported. |
| Begin unrelated work | Start a new session. |

> [!IMPORTANT]
> Separate conversations don't isolate file changes. Conversations using the same folder or worktree can edit the same files. Choose New Worktree for a nested or top-level session, where supported, when changes must stay separate.

## Start an agent session

For an independent task, follow the steps to start a session in the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) beside your editor, or in the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) across workspaces. Choose the workspace, harness, and [folder or worktree isolation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) before sending the first prompt.

On Windows, you can also open the Agents window by right-clicking the VS Code taskbar icon and selecting Agents Window.
