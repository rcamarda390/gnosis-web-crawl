---
title: "Understand AI agents: Agent harnesses and execution environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand AI agents: Agent harnesses and execution environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents-4.md
---

# Understand AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand AI agents: Agent harnesses and execution environments.

## Agent harnesses and execution environments

An agent harness is the runtime that coordinates the agent loop. It manages the session and connects the language model to tools. Different harnesses offer different tools and workflows, even when they use the same model. See [choose an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) for available options and organization restrictions.

Where you interact with an agent and where its work happens are separate:

* Client: the interface where you send requests, approve actions, and review results, such as the editor, Agents window, or a supported browser interface. The client can be on the same machine as the workspace or connect from another device.
* Execution environment: where workspace tools run and code changes are made. It can be on your machine, a connected host, inside a Dev Container, or in cloud infrastructure, depending on harness support.
* Model hosting: where the language model processes requests. This is independent of the client and execution environment. An agent can edit local files while sending model requests to a hosted provider.

For example, you can use a browser on your laptop to control a supported session on a remote development machine. The browser displays the session, while workspace files and commands stay on the remote machine.

The diagram shows how these parts connect in Agent Host-backed sessions, with local, remote, and managed cloud examples.

Diagram of a client connected to an Agent Host, with a harness coordinating context, model requests, permissions, and workspace tools. Deployment examples distinguish where the client connects from, where workspace tools run, and where the model is hosted.

Learn more about [agent harnesses and execution environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md).

## Capabilities that extend agent work

Agents can use additional capabilities for complex tasks and recurring workflows. These capabilities are not required for every request.

## Planning

Every agent decides which action to take next as part of the agent loop. For a complex task, use the built-in Plan agent to research the codebase, clarify requirements, and propose an implementation plan before code changes begin.

The planning workflow separates research and review from implementation. After you approve the approach, continue with implementation using the controls available for your harness. Learn more about [planning with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md).

## Subagents

For complex tasks, the main agent can delegate focused work to subagents. A subagent performs a specific task, such as researching a topic or analyzing part of a codebase, and reports the result to the main agent.

Subagents are useful when independent research would add large amounts of intermediate information to the main agent's [context window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

Key characteristics of subagents:

* Context isolation: each subagent works in its own context. The harness determines which instructions and conversation history it receives. In the Local harness feature(local-harness), subagents receive the delegated task and applicable instructions, not the main conversation history.
* Parallel execution: independent subtasks can run in parallel when the harness supports concurrent subagents, such as separate correctness and performance reviews.
* Focused results: the main agent uses the subagent's result without adding all of its intermediate work to the main context.

Subagents make their own model requests, so a smaller main context doesn't necessarily mean lower total token usage or [cost](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

You don't need to create a custom agent to use subagents. A [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) defines reusable instructions, tools, and model preferences that a subagent can use.

For example, the Plan agent can use subagents to research independent parts of a task before creating a plan.

Learn more about [using subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).
