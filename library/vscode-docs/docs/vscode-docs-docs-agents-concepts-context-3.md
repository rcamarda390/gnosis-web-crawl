---
title: "Understand context in AI agents: Explicit context"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand context in AI agents: Explicit context."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context-4.md
---

# Understand context in AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand context in AI agents: Explicit context.

## Explicit context

Add explicit context when you want to ensure that the agent considers a specific file, folder, symbol, image, web page, or other source. Type # in the chat input to choose a context item, or select Add Context (+ icon) in the chat input field.

Explicit context guides the agent toward relevant information but still counts toward the context window. Add only the sources that help the agent complete the current task. Learn more about [adding context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

> [!TIP]
> Providing focused context up front might reduce the searches and file reads the agent needs, which can lower AI credit use. Avoid adding unrelated or large sources because they also consume context window tokens. Learn more about [optimizing AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

## Context window and compaction

The context window is the maximum amount of information a language model can process in one request. The user message, conversation history, instructions, referenced files, and tool outputs all use space in this window.

When a conversation approaches the limit, VS Code automatically compacts older parts of the conversation into a summary. Compaction makes room for new information, but details from earlier messages might be summarized or omitted. You can also enter /compact in the chat input to compact the conversation manually.

To start with fresh conversation history while keeping the same workspace and code changes, [create another chat in the session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), where supported. Start a new session for an unrelated task or a different project. Neither action removes saved files, applicable custom instructions, or persistent memory. If an instruction should apply across conversations, store it in [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md). Learn more about [managing conversation context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Context isolation with subagents

An agent can delegate a focused task to a [subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md) that works in its own context and returns a result. This keeps intermediate work separate from the main conversation. Compaction, by contrast, summarizes content already in that conversation.

Context isolation is not code isolation. It doesn't by itself create a separate worktree or sandbox. An agent's access to files and tools depends on the [execution environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) and [permission controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).

Learn how to [delegate work to subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).
