---
title: "Manage agent sessions in VS Code: Continue between the Chat view and Agents window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Continue between the Chat view and Agents window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-3.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Continue between the Chat view and Agents window.

## Continue between the Chat view and Agents window

Supported Copilot and Claude sessions are available in both interfaces. Codex requires the [experimental Agent Host integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Switching interfaces doesn't change the session's harness, workspace, or worktree.

For a supported Copilot session with a project:

* From the Agents window: Select Open in Editor in the title bar. The editor opens the project with the session available in the Chat view.
* From the Chat view: Select Open in Agents Window from the view's ... menu.

From an SSH, WSL, or tunnel editor window, opening the Agents window selects the same remote and folder. For remote Dev Containers, it selects the source folder on that remote.

Supported tunnel connections can also reopen the same session in either window. For SSH, WSL, and Dev Containers, switching windows currently opens the folder without continuing the session.

Standalone Dev Container environments are an exception to this container limitation. For a [container created without a project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), Open in Editor can open its workspace and a supported session. This requires the Dev Containers extension pre-release, version 0.478.0 or later. For a container on WSL, the action is available only when this computer's Docker engine can access the environment's volume, as with a shared Docker Desktop engine. A separate Docker engine running only inside WSL isn't supported by this action.

To change the harness instead, see [Continue with a different harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Existing sessions aren't deleted. Contact the IT team that deployed the settings to discuss access.

## View sessions from other applications

You can open supported local sessions from Copilot CLI, the GitHub Copilot app, Claude Code, and Codex in either interface.

Open the sessions list filter and select External to choose which discovered sessions appear:

| Filter | Sessions shown |
|---|---|
| None | No external sessions. |
| Recent | Up to two most recently updated external sessions from the last seven days. At startup, sessions older than the second-most-recently updated local session are hidden. |
| Last 24 Hours | Sessions updated within the last 24 hours. |
| Last 7 Days (default) | Sessions updated within the last seven days. |
| Last 30 Days | Sessions updated within the last 30 days. |

The filter applies to both interfaces and is also configurable with setting(chat.agentSessions.showExternal) (Experimental). Discovery has separate limits: Copilot only considers supported local sessions updated within the last seven days, even if you select Last 30 Days.

When you open an external session in the Agents window, a one-time banner identifies its origin and lets you choose which external sessions to show. If that choice hides the open session, you're asked to confirm it. After you send a message from VS Code, the session is no longer external and the External filter no longer controls its visibility.

For an external Codex session, only one application can write to the chat at a time. If This chat is open in another app appears, fully quit the other application and select Retry. The transcript, draft, and attachments remain available while sending, queueing, and resending are blocked. Retry doesn't send the draft. Send it yourself after the banner disappears.

## Use Copilot CLI from the terminal

If the session's context menu includes Resume in Terminal, select it to continue in GitHub Copilot CLI. Not every harness or session type provides this action. Otherwise, continue in a supported VS Code interface.

To begin a separate terminal conversation, [start a new CLI session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md). Starting a new CLI session doesn't resume an existing conversation.
