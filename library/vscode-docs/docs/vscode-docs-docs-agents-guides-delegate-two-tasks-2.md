---
title: "Delegate two tasks without mixing their changes: 2. Choose isolation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Delegate two tasks without mixing their changes: 2. Choose isolation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-3.md
---

# Delegate two tasks without mixing their changes

> Source: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Delegate two tasks without mixing their changes: 2. Choose isolation.

## 2. Choose isolation

Choose where the agents can make changes before you send the prompts:

| Work arrangement | Appropriate use | File isolation |
|---|---|---|
| Nested sessions | Related questions or coordinated work that can share edits. | Nested sessions use the parent's folder or worktree by default. Supported nested sessions can use a different folder or a separate worktree. |
| Separate sessions using the same folder | Read-only investigation alongside implementation, or tasks you run one at a time. | Conversations are separate, but both sessions can edit the same working files. |
| Separate sessions, each with a new worktree | Independent implementation tasks you want to review and integrate separately. | Each task has its own working files and branch. Integration can still produce conflicts. |

For this walkthrough, use two separate sessions, each with New Worktree selected. Creating another chat or forking a conversation does not, by itself, create another worktree.

> [!CAUTION]
> Worktrees isolate working files, not the agent's access to your machine or external services. Use a trusted repository, choose a permission level for each session, and review the [permission and sandboxing controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) before proceeding. Worktree sessions support manual approvals and don't require Allow all, which skips tool approval prompts.

For isolation choices and requirements shared by both interfaces, see [Work with agents in worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

## 3. Prepare and delegate

Start both tasks from the same known-good commit so that you can review each result against the same baseline.

1. In your primary workspace, commit the changes that both tasks need. Commit or stash unrelated work, including untracked files you want to preserve. Confirm that the working tree is clean:

    ```shell
    git status --short
    ```

    No output means there are no tracked or untracked changes to account for. Ignored files aren't included.

1. Run the existing tests for both task areas. Resolve baseline failures before you start.

1. In the primary editor workspace, check out the branch you want both tasks to start from. Run Git: Create Branch from the Command Palette and enter integrate-agent-tasks, or another unused branch name. This creates and checks out a branch for the combined change.

    Use this integration branch as the base for both worktree sessions. If you later use Merge Changes in the Agents window, it merges each session back into its configured base branch, not an arbitrary destination chosen later.

1. Record the integration branch name and starting commit:

    ```shell
    git branch --show-current
    git rev-parse HEAD
    ```

    Keep the integration branch checked out in your primary workspace. Don't add changes to it until you reach the integration steps.

1. Start a separate session for task A in your preferred interface, and choose Copilot as the Session Target:

    | Interface | Start the session |
    |---|---|
    | Agents window | Select New Session, then select your local project folder. Follow the [session setup steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). |
    | Chat view feature(editor-worktrees) | Open the original project folder and select New Chat. Follow the [editor worktree setup steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md). |
