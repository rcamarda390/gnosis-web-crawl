---
title: "Work with agents in worktrees"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with agents in worktrees."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees-2.md
---

# Work with agents in worktrees

> Source: https://code.visualstudio.com/docs/agents/run/worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with agents in worktrees.

Choose where an agent changes files before you start a coding task. Use your current folder to work with existing edits, or a separate [Git worktree](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) to keep an independent task's changes apart. This article helps you choose isolation, prepare the worktree, bring reviewed changes back into your project, and clean up worktrees you no longer need.

Separate conversations don't automatically mean separate files. Chats in the same folder or worktree can change the same files, even when they have different conversation histories.

## Choose folder or worktree isolation

The available choices depend on the session's harness and execution environment.

| Aspect | Current folder | New worktree |
|---|---|---|
| Best for | Working with existing files and unfinished edits. | Independent tasks or alternative implementations. |
| Where edits go | Directly into the selected folder. | Into a separate working directory and branch. |
| Starting point | The folder's current files, including uncommitted changes. | Committed files from the session's base branch. |
| Uncommitted and untracked files | Available in the folder. | Not copied from the original folder. |
| Integration | Edits are already in the selected folder. | Review and integrate the worktree branch afterward. |

For parallel implementation tasks, use a separate worktree for each task. For related conversations that should share edits, use the same folder or worktree. Forking a chat doesn't by itself create another worktree.

> [!IMPORTANT]
> A worktree separates working files, not the agent's access to your machine or external services. Choose from the [permission levels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) your harness offers, and use [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) for operating system-level restrictions.

## Prepare a worktree

1. Use a Git repository with at least one commit and a harness that supports worktree isolation. Dev Container sessions work directly in the container workspace and don't offer New Worktree.

1. Commit the code the task needs. A new worktree doesn't include uncommitted or untracked files from the original folder.

1. Choose the session's base branch before starting work. Don't assume it is the branch currently checked out in your editor. For tasks you want to compare or integrate together, start each from the same known-good commit.

1. Prepare dependencies and local configuration in the new worktree before running the project.

Git-ignored files, such as installed dependencies and local configuration, are absent from new worktrees by default. Run your project's setup or [configure which ignored files to copy](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md). Only include configuration that is safe for the agent to access.

For large ignored folders, [symlinking instead of copying](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) is Experimental. Changes through a symlink affect the original folder, so don't use it for files that must stay isolated.

Worktrees can still share ports, databases, and other external resources. Use separate test resources or run conflicting checks one at a time.

## Start a worktree session

Choose the interface that fits how you want to work:

| Interface | Workflow |
|---|---|
| [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) | Choose New Worktree and a base branch in the session input. Coordinate sessions across projects or view several side by side. |
| [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) feature(editor-worktrees) | In VS Code Insiders, enable editor worktree support for a single local Git folder. Choose New Worktree before the first prompt. The editor's folder location follows the chat you open. |

Each interface has its own controls and defaults. Follow the linked setup instructions, and confirm the session's working directory and branch before editing, running commands, or committing.
