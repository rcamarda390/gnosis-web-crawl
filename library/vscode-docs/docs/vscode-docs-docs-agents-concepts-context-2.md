---
title: "Understand context in AI agents: How VS Code assembles context"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand context in AI agents: How VS Code assembles context."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context-3.md
---

# Understand context in AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand context in AI agents: How VS Code assembles context.

## How VS Code assembles context

Each time the agent sends a request to the language model, VS Code assembles a prompt from multiple sources:

Diagram showing the context window as a container with seven layers: system instructions, customizations, user message, conversation history, implicit context, explicit references, and tool outputs, with an arrow sending the assembled prompt to the language model.

* System instructions: built-in guidelines that define the agent's behavior.
* Customizations: AI customizations you set up, including custom agents, skills, and custom instructions.
* User message: the current request or follow-up message you send to the agent. This is one part of the full prompt sent to the model.
* Conversation history: the messages exchanged so far in the current chat.
* Implicit context: editor information, such as the active file or selection, when the interface, harness, and context settings include it.
* Explicit references: files, editor context, web content, and other sources you reference with #-mentions.
* Tool outputs: results from file reads, terminal commands, codebase search results, and other tool calls during agent sessions.

The context changes as the agent works. For example, the output of a code search can lead the agent to read a file, and that file can then inform the next model request. Information that isn't included in a request is unavailable to the model, but the agent can use tools to discover and add more information.

The agent can also retrieve context from external services through [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors) or other MCP tools. Connecting a service doesn't automatically load its data into the context. Results become tool output when an agent retrieves them.

## Workspace indexing

VS Code uses a semantic index to find code by meaning rather than only by exact keywords. The index helps the agent locate relevant snippets quickly, especially in a large codebase. It doesn't add your entire workspace to every model request.

VS Code builds and maintains the index automatically. If a semantic index isn't available yet, the agent can still find context by using text search, file search, and language intelligence.

Learn more about [workspace indexing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md).

## Implicit context

VS Code can use your editor activity to provide context to a request or suggest an attachment. This behavior depends on the interface, harness, and context settings:

* In the Chat view, the active file, notebook, or selected text can provide editor context.
* With the Local harness feature(local-harness) and the default context settings, Ask includes active editor context. Agent suggests the active file as an attachment, while selected text is included.
* Agent Host sessions, such as Copilot, can also receive active editor context automatically. The Local harness feature(local-harness) behavior doesn't apply to every agent.
* In the Agents window, implicit editor context is off by default. Add the files or project context that the request needs.

A suggested attachment isn't the same as an explicitly attached file. When a source is important, [add it to the request](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) instead of assuming that an open editor supplies the full file. The agent can also gather more context through its tools.
