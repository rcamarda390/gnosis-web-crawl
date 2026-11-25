---
title: "Understand context in AI agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand context in AI agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context-2.md
---

# Understand context in AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand context in AI agents.

Context is the information available to an AI agent and its language model while they work on your request. It can include conversation history, files from your workspace, tool outputs, custom instructions, and references you add to your prompt.

The language model reasons over this information to decide what to say or do next. The agent can use [tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md) to gather more context, take actions, and evaluate the results. This article explains how VS Code assembles and discovers context, and how to work within context window limits.

## Why context matters

A prompt with relevant files, clear instructions, and focused history produces better results than a vague prompt with no context. The language model can only reason over information included in its current context.

You don't need to identify every relevant file before you start. During the [agent loop](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md), the agent can search your workspace, read files, run commands, and add the results to the context for its next step. Explicit references are useful when you already know which information the agent should consider.

Conversation history is scoped to a chat and isn't automatically shared with other chats or sessions. Context can be passed explicitly, such as in a delegated task or a [handoff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md). Persistent sources, such as [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) or [agent memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md), can also provide information across conversations.

## Context, knowledge, and memory

Several sources help an agent respond, but they have different lifetimes:

| Source | What it provides | What persists |
|--------|------------------|---------------|
| Model training | General capabilities and knowledge learned before your request. | The model's trained knowledge is separate from your chat. It doesn't automatically include your project. |
| Current context | Information included in a particular model request, such as your message, files, and tool results. | Later requests need to include that information again, or retrieve it when needed. |
| Conversation history | The discussion and tool activity in the current chat. | Saved history can outlast a request, but the model only sees the portion included in its context, which can be summarized. Other chats don't automatically inherit it. |
| Custom instructions | Reusable guidance, such as project conventions and test commands. | Instructions remain in their configured source and apply when the harness discovers and includes them. |
| Memory | Selected preferences or project facts stored separately from the conversation. | Retention and sharing depend on the memory system. A saved fact must be retrieved to inform a response. |

Adding context is not the same as training a model. Correcting an answer can guide later responses while that correction remains in context, but doesn't by itself update the trained model or establish memory in other chats. Separate provider policies govern data retention and use for training. See [where information goes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).

For example, put a required project test command in [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) rather than relying on an earlier chat. Use [memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md) for supported preferences and reusable facts, and review saved information for accuracy.
