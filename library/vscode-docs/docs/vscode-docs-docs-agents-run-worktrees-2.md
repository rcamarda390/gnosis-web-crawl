---
title: "Work with agents in worktrees: Review and integrate changes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with agents in worktrees: Review and integrate changes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md
---

# Work with agents in worktrees

> Source: https://code.visualstudio.com/docs/agents/run/worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with agents in worktrees: Review and integrate changes.

## Review and integrate changes

Switching chats or opening another worktree doesn't merge changes into your original folder. Review each task's complete changes, including untracked files, and run the relevant checks in its worktree. Follow [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) for the controls available in each interface.

Commit the changes you want to keep, then [merge the worktree branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) into your intended destination branch or use your team's pull request workflow. The Agents window also provides [integration actions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) for supported sessions.

After combining changes, rerun the relevant checks on the destination branch. Keep the sessions and worktrees available until you have preserved the changes and validated the combined result.

## Clean up session worktrees

Reclaim disk space from inactive or leftover agent-managed worktrees while retaining their branches. In VS Code Insiders, the same cleanup editor is available in the regular editor window and the Agents window, including for supported connected remote hosts.

Cleanup marks listed sessions done, commits nonignored changes, including untracked files, to their branches, and schedules the worktree folders for removal. Branches and session history are retained, so [restoring a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) re-creates its worktree. Worktrees used by other sessions or chats are protected.

> [!CAUTION]
> Ignored files in removed worktrees are deleted. Copy out any local configuration or other ignored files you need before confirming cleanup.

1. Run Chat: Open Worktree Cleanup from the Command Palette (kb(workbench.action.showCommands)) in either window.

1. Choose an inactivity filter and, if needed, a workspace.

1. Review the selected worktrees, including their hosts, branches, paths, and estimated sizes. Clear any selected worktrees you want to keep. Cleanup can include sessions outside the editor's current workspace.

1. Save open file edits in the selected worktrees, then select the cleanup button.

1. Review the confirmation, including any remote hosts, then select Clean Up.

Cleanup also includes eligible leftovers from done sessions and agent-managed worktrees without a listed session. The latter retain their branches but have no conversation to restore. For worktrees you manage yourself, see [Remove a worktree](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md).

## Clean up remote worktrees and handle failures

Remote cleanup requires a connected host that supports it and removes files on that host, not your client machine. Check the host as well as the path, especially when hosts use identical folder paths.

If the host is unavailable or unsupported, connect or update it, then refresh. If the connection drops during cleanup, reconnect and refresh to verify the result.

For failures, follow the worktree's status and error: a retry might already be scheduled, or you can select an eligible worktree to retry. Resolve any use by another session or chat first. Unknown size estimates and pending or failed cleanup don't confirm removal.

## Configure cleanup suggestions

In Automatic Cleanup, use setting(chat.agentSessions.sessionStorageCleanupSuggestion.enabled) (Experimental) to control suggestions in the Agents window. Suggestions aren't shown in the regular editor window and don't monitor remote free disk space. See the [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md) for defaults and thresholds.

You can also configure [automatic completion and deletion retention](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). These aren't required for manual cleanup.

## Related resources

* [Delegate two tasks without mixing their changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md)
* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
