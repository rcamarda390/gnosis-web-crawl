---
title: "Understand AI agents: Agent loop"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand AI agents: Agent loop."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents-3.md
---

# Understand AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand AI agents: Agent loop.

## Agent loop

The agent loop enables an agent to work through a task instead of producing a single response. At each step, the agent evaluates its progress and chooses the next action. The output of that action informs the next decision.

Screenshot showing a diagram of the agentic loop from the user prompt through reasoning, tool calls, updates, and final review.

For example, when you ask an agent to add validation to a form, the loop typically includes these stages:

1. Understand: The agent finds the form, reads related code and tests, and identifies the project's existing validation patterns.
1. Act: The agent updates the form and adds or modifies tests.
1. Validate: The agent runs the relevant tests and checks for errors. If validation fails, it diagnoses the result, makes another change, and validates again.

Simple questions might require only a few file reads. Larger implementation tasks might repeat the loop many times as the agent edits code, runs tests, and fixes problems.

## Choose what the agent should do

An agent doesn't need to change code to be useful. Start by deciding what outcome you want:

| Intent | Example request | What to review |
|--------|-----------------|----------------|
| Understand | 'Explain how this form validates an email address.' | The explanation and the source code it references. |
| Plan | 'Propose how to add server-side validation. Identify decisions before implementation.' | The approach, assumptions, and verification steps before approving implementation. |
| Implement | 'Add server-side validation and tests for invalid email addresses.' | The code changes, test results, and behavior of the app. |

Supported harnesses offer built-in agents such as Ask, Plan, and Agent for these intentions. See [choose a built-in agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and [plan work with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) for the available workflows.

Describe your goal, constraints, and how to verify success. A request to 'explain without making changes' guides the model, but doesn't change its available tools or permissions. Use the appropriate agent and [permission controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md) when you need to restrict actions.

## Stay in control

An agent can take actions, but you remain responsible for directing the task and deciding which changes to keep. During a session, you can:

* Choose which tools are available and which tool calls require approval.
* Review an approval request before an action runs.
* Send another message to add context or redirect the work.
* Stop the agent if it is taking the wrong approach.
* Review changed files and validation results before you keep the changes.

Learn more about [trust and safety controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).

## Sessions

A session is the unit of work with an agent. It brings together the workspace, code changes, and execution state for a task. Depending on the harness, a session can contain multiple chats, each with its own conversation history.

Sessions can run in parallel. Both the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) support agents, but the harness determines whether you can continue the same session in both interfaces. For example, Local harness sessions feature(local-harness) are editor-only. Sessions can use the same folder or separate worktrees, so separate conversations don't necessarily isolate code changes. Learn about [session compatibility, execution environments, and handoff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md).
