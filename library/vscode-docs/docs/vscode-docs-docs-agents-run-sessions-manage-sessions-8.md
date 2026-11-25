---
title: "Manage agent sessions in VS Code: Delete sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Delete sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-9.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Delete sessions.

## Delete sessions

> [!CAUTION]
> Deletion is permanent. Integrate or commit worktree changes first: uncommitted files that exist only in a removed worktree can be lost. To hide a session without deleting it, archive it instead.

Right-click a session and select Delete. For Copilot harness sessions, this also removes associated worktrees created for the session. A shared worktree remains while another session still uses it and is removed only after the last linked session is deleted or archived.

For sessions in a project's configured Dev Container, deletion removes the container only when no other session or unsent draft uses it, even if automatic idle shutdown is off. Deleting a session in a standalone Dev Container doesn't remove that container or its workspace files. To remove those resources, [delete the container in Remote Environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

To delete an individual chat in the Agents window Multiple presentation, select Delete Chat in its tab's context menu, or press kb(sessions.chatCompositeBar.deleteChat) while it has focus.

## Clean up session worktrees

Archive or mark a session done to finish its conversation without deleting its history. To reclaim disk space from multiple inactive sessions or leftover worktrees, use Chat: Open Worktree Cleanup. Marking a session done doesn't guarantee that its worktree was removed.

For the shared procedure in the regular editor window and Agents window, including remote hosts, preservation rules, and failures, see [Clean up session worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

## Automatically clean up merged sessions

feature(automatic-session-cleanup)

For Copilot, Claude, and the [experimental Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), configure two separate inactivity periods. Both default to 0 (off). Use positive whole numbers of days, with 15 recommended:

* setting(chat.agentSessions.autoMarkAsDoneMergedSessionsAfterDays): Days before an eligible session is automatically marked done.
* setting(chat.agentSessions.autoDeleteMarkedAsDoneMergedSessionsAfterDays): Grace period after automatic completion before permanent deletion.

Eligible sessions aren't in progress, exceed the inactivity threshold, have at least one merged pull request, and have no related open pull requests. External sessions aren't eligible. Checks run at startup and hourly while either setting is on.

Only automatically completed sessions qualify for automatic deletion. Manually completed sessions don't qualify. Restoring an automatically completed session clears its deletion eligibility.

Unlike manual archiving, automatic cleanup removes a worktree only if its branch tracks an upstream and has no outgoing commits or uncommitted changes. Unknown Git state or unmet conditions retain the worktree. It is never force-removed.

When a merged pull request makes a session eligible, Configure Automatic Cleanup in the Mark as Done suggestion opens both settings without turning them on.

To retain or share conversation content separately, [export a chat as JSON or copy messages as Markdown](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md). Review the contents before sharing.
