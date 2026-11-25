---
title: "Manage agent sessions in VS Code: Organize sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Organize sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-8.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Organize sessions.

## Organize sessions

Keep related work together or prioritize what needs attention without finishing the session:

* [Pin sessions and create custom groups](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) to keep related tasks accessible.
* [Triage sessions with Inbox mode](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) to acknowledge or defer work without archiving it.
* [Move chats between sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) to reorganize conversations without changing their working folders.

## Finish and restore sessions

Choose the action that matches what you want to keep:

| Action | Effect |
|---|---|
| Close a chat tab | Hide the conversation without deleting it. Reopen it when needed. |
| [Acknowledge](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) | Clear current Inbox activity without stopping, marking read, or archiving the session. Unpinned sessions move to Acknowledged until new activity or a new notification. |
| Archive or mark as done | Remove completed work from the active list while retaining its conversation. Worktree or container resources can be removed as described below. |
| Delete | Permanently remove the conversation. Associated worktrees or containers can also be removed. |

## Archive sessions

1. Hover over the session and select Archive (Chat view) or Mark as Done (Agents window).

1. To find it later, select the Archived or Done list filter.

1. To continue, right-click the session and select Unarchive (Chat view) or Restore (Agents window).

Screenshot showing the archive action for an agent session in the sessions list.

For a worktree session, archiving commits uncommitted changes to the session branch before removing the worktree folder. If changes can't be preserved or the folder can't be removed, the worktree remains. The branch and commits are retained, so restoring re-creates the worktree.

For a session in [your project's configured Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), marking done removes the container without waiting for idle shutdown, but only if no other session or unsent draft uses it. Restoring starts a replacement container. To retain container-stored conversations across replacements, [configure a persistent state volume](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) feature(dev-container-state-volume) before creating the container.

Marking a session as done doesn't remove a [standalone Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). Manage that container separately in Remote Environments.

> [!NOTE]
> A Local session automatically archived by [enterprise runtime policy enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) remains read-only while the policy applies. Continue in its replacement Copilot session instead.

## Mark an individual chat as done

In the Agents window, expand the parent session, right-click an additional chat, and select Mark as Done. This hides it from the active list and closes its tab without affecting the parent or other chats. Its title and transcript are preserved after reload.

To restore it, select the global Done filter or right-click the parent and select Show Done Chats. Right-click the done chat and select Restore.

Main chats, side chats, and subagent chats can't be marked done independently.
