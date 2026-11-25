---
title: "Use the Chat view: Work in separate worktrees"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/chat-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Chat view: Work in separate worktrees."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view-3.md
---

# Use the Chat view

> Source: https://code.visualstudio.com/docs/agents/run/chat-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Chat view: Work in separate worktrees.

## Work in separate worktrees

feature(editor-worktrees)

Keep changes from parallel agent tasks separate without opening another editor window. Each chat can work in its own Git worktree, and the editor's folder location follows the chat you open. For isolation choices, starting code, and dependency setup, see [Work with agents in worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

This workflow requires VS Code Insiders, a single local Git folder with at least one commit, and a harness that supports worktree isolation, such as Copilot.

1. Enable setting(chat.editorWindow.enableWorktree), which is off by default.
1. Start a new chat and choose your harness.
1. Select New Worktree before sending the first prompt. If the chat input shows a folder picker, open it to select New Worktree.
1. Describe the task and send your prompt. The chat works in a new worktree on its own branch, separate from your original folder.

If the Work in Parallel callout appears, choose Use New Worktree to separate the task's changes, or Continue in Folder to share the folder. Later new chats use your answer as their default.

## Switch between locations

Open a chat from the sessions list to work in its location. Explorer and Source Control show that location's files, changes, and branch. To switch locations directly, select Folder Location in the Status Bar, then choose the original folder or an entry under Worktrees. Check the location and branch before editing or committing.

Screenshot showing the Folder Location menu with two worktrees and the current worktree identified in the menu and Status Bar.

> [!IMPORTANT]
> Existing terminals keep their working directories when the editor changes location. Check a terminal's directory before running commands, or open a new terminal in the current location. A user-initiated location switch asks you to stop affected debug sessions and tasks with Stop and Switch. Automatic location changes can leave them running in the previous location.

Switching locations doesn't integrate changes. When the task is ready, [review and integrate the worktree changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

To reclaim disk space afterward, run Chat: Open Worktree Cleanup without leaving the editor window. Follow [Clean up session worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) to review what is preserved before removing worktrees.

## Work with the agent

Keep the code and its checks beside the conversation as you work:

1. Provide relevant context: Point to the files, symbols, or behavior you want to discuss, and describe the outcome you need. Learn how to [add context to a request](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

1. Ask for an explanation or a change: For example, ask where a behavior is implemented before requesting a fix. Follow the [codebase exploration guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) for a read-only task, or the [add a feature guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md) to plan and implement a change in your own project.

1. Review and steer the work: Inspect the agent's responses, proposed actions, and changes while using your editor, terminal, debugger, and tests. In a Copilot harness session, expand the working set feature(editor-working-set) above the chat input to review tracked edits and use Keep or Undo. Edits are already saved; Keep clears their pending-review state. You can also select a changed file in the response to inspect its diff. For revisions, approvals, and sending a correction while work is running, see [Use chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md).

1. Validate before integrating: Check the agent's test results and run the relevant checks yourself. See [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) for feedback, checkpoints, and recovery.

The Copilot working set works without Git, but only lists changes made through tracked edit tools, not terminal commands. Review other changed files separately. See [review controls by harness and interface](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) for the complete workflow.
