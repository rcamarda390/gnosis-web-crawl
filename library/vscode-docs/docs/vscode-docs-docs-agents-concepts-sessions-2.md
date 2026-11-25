---
title: "Understand sessions and chats: Choose a new chat, a fork, or a new session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand sessions and chats: Choose a new chat, a fork, or a new session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions-3.md
---

# Understand sessions and chats

> Source: https://code.visualstudio.com/docs/agents/concepts/sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand sessions and chats: Choose a new chat, a fork, or a new session.

## Choose a new chat, a fork, or a new session

Continue in the same chat when you're working on the same task and its conversation history is still relevant. When you need a separate conversation, choose based on whether you want to retain that history and share the same workspace.

| Choose | When to use it | Conversation history | Workspace and code changes |
|--------|----------------|----------------------|----------------------------|
| [Nested session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) | Work on a related task with a fresh conversation, such as writing tests for the feature another chat is implementing. | Starts without the other chats' history. | Uses the parent session's folder or worktree by default. Supported nested sessions can use another folder or a separate worktree. |
| [Fork a conversation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) | Explore an alternative approach while retaining the requirements and discussion so far. | Inherits the source conversation up to the fork point. The original conversation remains available. | Can share the original session and worktree. Forking doesn't guarantee separate code changes. |
| [New session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) | Start an unrelated task, work in another project, or choose a separate execution environment or worktree. | Starts without the previous chat's history. | Uses the folder or worktree selected for the new session. |

A fork can open as another chat in the same session or as a new session, depending on the harness. Forking a conversation isn't the same as creating a Git branch or a separate worktree. For example, a fork of a Copilot worktree session continues to use the original worktree.

## Choose a new chat, a fork, or a new session (cont. 1)

> [!IMPORTANT]
> Separate conversations don't guarantee separate files. If two chats or sessions use the same folder or worktree, their edits affect the same files. Choose separate worktrees for nested or top-level sessions, where supported, when changes must stay separate. Learn how to [choose where an agent makes changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

Sessions can run in parallel and keep running when you switch between them. To return an existing conversation and affected workspace files to an earlier point instead of branching the conversation, see [Restore a checkpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

## Sessions across surfaces

You can access and continue the same live Copilot or Claude session in the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). To use Codex in both interfaces, configure the [experimental Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Switching between these interfaces doesn't create a session, fork the conversation, or change its harness, workspace, or worktree.

Availability depends on the [harness requirements and organization policies](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Navigation and management controls differ between interfaces.

> [!NOTE]
> For Local harness sessions: feature(local-harness) Use the Chat view in an editor window. These sessions aren't available in the Agents window. Sessions from the OpenAI Codex extension are also editor-only.

Some sessions created in other applications can also be discovered and continued in VS Code. See [view sessions from other applications](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) for supported integrations.
