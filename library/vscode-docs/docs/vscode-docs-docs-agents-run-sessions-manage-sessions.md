---
title: "Manage agent sessions in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-2.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code.

Use the sessions list to return to an agent task, monitor ongoing work, and put completed work away. This article shows how to manage sessions in the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

A [session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md) groups the workspace, code changes, and conversations for a task. Each conversation has its own history and context. If you're starting your first task, follow the [agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).

## Find and resume a session

Open an existing session to continue its conversation rather than start the task again.

For an unsent New Session request in the Agents window, [resume a saved draft](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) instead.

1. Open the sessions list in the interface you use:

    | Interface | Location and scope |
    |---|---|
    | Chat view | The list is at the top of the view and shows sessions for the current workspace, grouped by time. With no workspace open, it shows sessions across workspaces. |
    | Agents window | The list is in the left sidebar and shows sessions across workspaces. Sessions are grouped by workspace by default. |

1. Select the session to open its conversation.

1. If your session is completed, it may not appear in the active sessions list. Change the list filter from active sessions to Archived (Chat view) or Done (Agents window).

1. Review the previous messages and changes before sending a follow-up. For an archived session, restore it first.

If the list isn't visible in the Chat view, right-click in an empty chat and select Show Sessions. For display options, see [sessions list layout](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md).

With [editor worktree support](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) feature(editor-worktrees) enabled, opening a chat can also switch the editor's folder location to that chat's worktree. Check Folder Location in the Status Bar before editing or running commands.

## Find a missing session

Check these items before creating a replacement session:

* Workspace and host: Open the original workspace or connect to the host where the session runs. The Agents window lets you browse across workspaces.
* State filters: Include Archived or Done sessions, not only active sessions.
* Other applications: Check the External filter and discovery limits.
* Supported interface: Local harness sessions feature(local-harness) and sessions from the OpenAI Codex extension are editor-only. Check [which sessions support both interfaces](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md).

To find earlier work by topic, file, or pull request instead of browsing the list, [query session history](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md). Synced history doesn't by itself provide access to a running agent.
