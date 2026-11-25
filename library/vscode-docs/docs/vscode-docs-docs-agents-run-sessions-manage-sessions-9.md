---
title: "Manage agent sessions in VS Code: Move a chat to another folder or worktree"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Move a chat to another folder or worktree."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-8.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Move a chat to another folder or worktree.

## Move a chat to another folder or worktree

In the Agents window, continue a task in another folder or a new worktree without losing its conversation history. This requires a single-chat Agent Host session with one local folder. Use the Copilot harness, or [Codex (Experimental)](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) in Interactive mode.

Ask the agent to move the chat. There isn't a separate move button:

```prompt
Move this chat to <absolute folder path> and continue the current task there.
```

The destination must be on the same host. To isolate implementation before making changes, request a new worktree instead:

```prompt
Continue this task in a new Git worktree of the current repository before implementing it.
```

Confirm the destination and whether to use it directly or create a worktree. Review tool approvals and Workspace Trust requests. The agent finishes its turn and moves the chat. Wait for the workspace-change notice and automatic continuation before sending more prompts.

A folder move uses the destination's existing files, without moving or copying the original files. A new worktree starts from committed Git state and requires at least one commit. Uncommitted changes stay in the original folder, except files copied by configured worktree include rules. See [code isolation prerequisites and file-copy behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

## Related resources

* [Understand sessions and chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md)
* [Use chat to send and steer requests](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md)
* [Delegate two tasks without mixing their changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md)
