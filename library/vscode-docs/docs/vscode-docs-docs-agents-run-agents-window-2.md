---
title: "Use the Agents window: Start an agent session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Start an agent session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-3.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Start an agent session.

## Start an agent session

Choose a task with a clear outcome and checks you can run to verify it. The following steps start a session in a local project. For other environments or tasks without a project, see Other ways to start a session.

Screenshot showing the new session input with environment, workspace, and context controls.

1. Select New Session at the top of the sidebar or press kb(workbench.action.chat.newChat). To start directly in a specific workspace, hover over the workspace in the sessions list and select + (New Session).

1. Select This Computer from the environment picker above the input. In the workspace picker, select a recent folder or Open Folder.

    If the workspace isn't trusted, review the [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) prompt before you continue.

1. For a Git repository, choose Branch to work in your current folder or New Worktree to keep changes separate. Review the isolation choices and requirements before you send the prompt.

1. Review the permission level in the input toolbar. It controls which actions need your approval and is separate from file isolation. Learn about [permission levels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

1. Describe the outcome you want, any constraints, and how the agent should check its work. Press kbstyle(Enter) to submit the prompt.

    For additional context, select Add Context (+). If prompted, select a repository first. Pasting an issue or pull request URL into the prompt also adds it as a context attachment.

    You can optionally change the [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), agent, or model.

## Start an agent session (cont. 1)

> [!TIP]
> To start a session in the background without navigating into it, press kbstyle(Alt+Enter) or hold kbstyle(Alt) and select Send. Focus stays in the composer so you can start another task. Select Open Session in the confirmation to open the sent conversation. With [Inbox grouping](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) selected, you can also press kbstyle(Ctrl+Enter) (kbstyle(Cmd+Enter) on macOS).

## Choose where an agent makes changes

For a Git workspace, use the isolation dropdown above the input to choose where the agent edits files:

* Branch: Work directly in the selected folder. If you choose another local branch, switching branches requires a clean working tree.
* New Worktree: Work in a separate directory and branch. Use the branch picker to choose the base branch before sending the prompt. Choosing a base branch doesn't switch the branch in your active workspace.

Screenshot showing the isolation dropdown with Branch and New Worktree options above the input.

For the folder-versus-worktree comparison, Git requirements, and dependency setup, see [Work with agents in worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md). To change the initial choice, configure isolation defaults.

Dev Container sessions work directly in the container workspace and don't support New Worktree. See Run a session in a Dev Container.

> [!IMPORTANT]
> Worktrees isolate working files, not the agent's access to your machine or external services. Review the [permission and sandboxing considerations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) before starting a task.
