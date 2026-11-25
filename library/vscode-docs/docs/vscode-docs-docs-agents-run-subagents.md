---
title: "Use subagents in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/subagents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use subagents in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-2.md
---

# Use subagents in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/run/subagents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use subagents in Visual Studio Code.

A subagent performs a focused task in its own context and returns a result to the main agent. This keeps intermediate research or review out of your main conversation while letting the main agent use the findings to continue its work.

You don't need to create a custom agent file to use a subagent. For a one-off task, request delegation in your prompt. For a recurring specialist with particular instructions and tools, create a custom agent and use it as a subagent.

The main workflow below uses the Copilot harness. See harness differences before reusing configuration with another harness.

## When to use subagents

Delegate work with a clear scope and a result the main agent can use. The following scenarios are common use cases for subagents:

* Research before implementation: find relevant files, existing patterns, or library options and return a recommendation.
* Compare approaches: investigate independent solutions and combine the findings.
* Review changes: check a substantial change for correctness or missing tests without mixing the review's intermediate work into the main conversation.

For a quick lookup or a small edit, a direct request is usually enough. Subagents make their own model requests, so a smaller main context doesn't necessarily mean lower total usage or cost. Delegate independent work in parallel only when the tasks don't depend on each other's results.

## Should I use a subagent or a nested chat?

The difference is who directs the work, not who creates the conversation:

| Choose | When to use it |
|---|---|
| Subagent | You want the main agent to delegate a focused task and use the returned result to continue its work. |
| Nested chat | You want a separate, interactive conversation for related work, with your own questions and follow-up instructions. The UI calls this a nested session. |

Diagram showing a main session containing a main chat, a nested session, and a subagent. You send requests to the main and nested chats. The main agent delegates a task to the subagent and receives its result.

Nested sessions can be created by you or an agent. The arrows show how requests and results flow, not who creates each conversation.

For example, ask a subagent to investigate authentication before the main agent changes it. Start a nested chat if you want to discuss authentication design choices yourself while keeping that discussion separate from implementation.

A new nested chat starts without the other chats' history. A subagent receives the task and context supplied through delegation, with details determined by its harness. Include the requirements and constraints needed for the work rather than assuming another conversation knows them.

Separate contexts don't guarantee separate files. Conversations using the same folder or worktree can affect the same code. For independently directed work whose edits must stay separate, [create a nested session with a separate worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), where supported.
