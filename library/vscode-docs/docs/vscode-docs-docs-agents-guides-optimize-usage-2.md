---
title: "Optimize AI credit usage in VS Code: Start new chats for new tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Optimize AI credit usage in VS Code: Start new chats for new tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage-3.md
---

# Optimize AI credit usage in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Optimize AI credit usage in VS Code: Start new chats for new tasks.

## Start new chats for new tasks

As a conversation grows, it accumulates context from previous messages, tool outputs, and file contents. When you switch to an unrelated task in the same session, the model still processes all that irrelevant history, which consumes tokens without improving results.

Start a [new agent session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) (kb(workbench.action.chat.newChat)) when you change topics. This gives the model a clean context window focused on the current task.

## Fork conversations

When you want to explore an alternative approach or ask a side question, [fork the conversation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) instead of re-prompting from scratch. Forking creates a new session that inherits the existing conversation history, so you don't need to re-establish context.

* Type /fork in the chat input to fork the entire session up to the current message.
* Hover over a previous message and select Fork Conversation to fork from a specific checkpoint.

## Keep the tool catalog focused

Large tool catalogs increase the input context and make tool selection more complex. Tool calls also add their output to the [context window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md). Expose only the tools relevant to the current task:

* Use the Configure Tools button in the chat input field to select individual tools or MCP servers for the current request. Search the tools picker and add another tool when the task needs it.
* In [custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md), use the tools property to give each agent a narrow, task-specific tool set.

For organizations with a large internal tool catalog, consider providing a curated command-line interface for common workflows. The agent can invoke the commands through the terminal tool without loading every operation as a separate MCP tool. This approach requires your organization to maintain and secure the command-line interface.

For more information, see [use tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Batch repetitive operations

Repeated submit, poll, and retrieve tool calls add intermediate results to the model context. For deterministic or bulk workflows, use a script or command-line tool to run the loop outside the agent conversation and return only the final result.

For example, instead of asking the agent to issue and inspect many similar database queries one at a time, use a reviewed script that runs the query batch and produces a concise summary. Run the script with the terminal tool, then give the summary to the model for analysis. Benchmark the scripted and interactive versions of your workflow because the savings depend on the tools, results, and task.

## Ground the agent before broad exploration

Relevant context helps an agent avoid failed searches, unnecessary tool calls, and incorrect changes. Before broad exploration:

* Make sure the [workspace semantic index](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) is available, and use #codebase when you want to explicitly ground a request in the indexed codebase.
* Provide the relevant files, errors, constraints, and success criteria in the prompt.
* Use symbol-aware search and focused MCP or command-line tools for authoritative project and organization data.
* Add stable project conventions to [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) so the agent does not rediscover them in every session.

Grounding should narrow the search space, not preload every available source. Include the smallest set of authoritative context that lets the agent complete the task.
