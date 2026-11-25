---
title: "Understand sessions and chats"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand sessions and chats."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions-2.md
---

# Understand sessions and chats

> Source: https://code.visualstudio.com/docs/agents/concepts/sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand sessions and chats.

A session is the unit of work with an agent in Visual Studio Code. It brings together the workspace and code changes for a task. A chat is a conversation within that session, and a session can contain multiple chats when the harness supports them.

This article explains how conversations relate to the workspace and helps you choose between continuing a chat, forking a conversation, and starting a new session. It also distinguishes continuing live work from accessing saved history.

To create and organize sessions, see [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## What is a session?

A session contains one or more chats. Each chat records your prompts, the agent's responses, the tool calls it makes, and the [context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md) it accumulates along the way. Its conversation history contributes to the language model's [context window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) and isn't automatically shared with other chats or sessions.

Use a session to organize related conversations, follow their progress, and review their combined results.

The session's [execution environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) determines where it works on code. Depending on the harness, a session can use a workspace on your machine or a connected host. It can also work inside a Dev Container in either location. A container changes the development environment, not how the session organizes the conversation and task.

## Chats within a session

The session starts with a main chat. Where supported, additional conversations appear beneath that session:

| Conversation | Who directs it | Relationship to the other chats |
|--------------|----------------|---------------------------------|
| Main chat | You send requests to the agent. | The starting conversation for the session. |
| Nested session | You prompt another conversation independently. | Grouped under the parent session. A new nested session starts without the other chats' conversation history. |
| Subagent chat | An agent delegates a focused task. | The subagent works in its own context and reports a result to the delegating agent. |

Grouping conversations together doesn't automatically share what the agents know. Each chat has its own history. Nested sessions use the parent session's folder or worktree by default, so they can work on the same saved files without sharing the discussion.

Supported nested sessions can use a different folder or worktree, and some harnesses support different agent configurations for each chat. For compatibility and setup, see [run multiple chats in a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). To delegate work rather than direct another conversation yourself, see [subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).

For example, you're adding a sign-in form. Use one chat to build the form and another chat in the same session to write tests. The test-writing chat can read the implementation files once they're saved, but it doesn't inherit the first chat's conversation. Include requirements such as rejecting an empty email address in the second chat's prompt, rather than relying on your earlier discussion.

## Chats within a session (cont. 1)

Both chats can edit the same files if they use the same folder or worktree. When you need separate working directories, choose New Worktree for a nested session, where supported, or use separate top-level sessions with [worktree isolation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).
