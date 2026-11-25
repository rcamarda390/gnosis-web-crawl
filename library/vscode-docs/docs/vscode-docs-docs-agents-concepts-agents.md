---
title: "Understand AI agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand AI agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents-2.md
---

# Understand AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand AI agents.

An agent is an AI system that uses a language model and [tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md) to complete a goal on your behalf. A language model generates responses based on the information in a prompt. An agent goes further by gathering context, taking actions in your development environment, evaluating the results, and repeating these steps as needed.

You choose the goal, control which actions require approval, and review the resulting changes. This article explains how the agent loop works and introduces the sessions, planning, subagents, memory, and customizations that support agentic work.

For an overview of AI workflows in VS Code and where to work with agents, see [Build with AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with agents">
Complete a short quickstart to create and validate an app with an agent in VS Code.

* [Start the agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md)

</div>

## Start with the essentials

You don't need to configure every agent option before your first task. Read this article to understand the agent loop, then explore these concepts in order:

1. [Language models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md): what a model can do, its limitations, and how tokens and context limits affect your work.
1. [Context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md): what information the agent uses and what it remembers across conversations.
1. [Tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md): how an agent reads code, makes changes, and checks results.
1. [Sessions and chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md): how to organize conversations and keep code changes separate.
1. [Trust and safety](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md): how to control actions, review results, and understand data handling.

When you need to adapt the experience, learn about [agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) and [customization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md). These are deeper choices, not prerequisites for the [agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).

## How the concepts fit together

The core concepts work together each time you send a request:

1. Request: You describe a goal and provide any requirements or constraints.
1. Context and reasoning: VS Code assembles relevant [context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md), such as files and conversation history. A [language model](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) reasons over that information and determines the next action.
1. Tool action: The agent uses [tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md) to gather more information or act on your environment, such as reading a file, editing code, or running a command.
1. Validation: The result of the tool call returns to the model as context. The agent evaluates its progress and decides whether to take another action.
1. Review: When the task is complete, you review the response, code changes, and validation results.

The repeated reasoning, action, and validation steps form the agent loop. A [session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md) keeps the conversation and task state together. An [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) coordinates the loop, while the execution environment determines where tools run and code changes are made.
