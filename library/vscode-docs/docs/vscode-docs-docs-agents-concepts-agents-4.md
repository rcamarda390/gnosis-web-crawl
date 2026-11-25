---
title: "Understand AI agents: Memory"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand AI agents: Memory."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents-3.md
---

# Understand AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand AI agents: Memory.

## Memory

Memory retains selected preferences and codebase knowledge separately from conversation history. It can help an agent reuse a project fact in another conversation without you repeating it. It is not a complete record of everything you discussed, and a saved fact still needs to be retrieved to inform a response.

The harness determines how memory is stored, shared, and retrieved. Compare [context, instructions, and memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md), then learn how to [use and manage agent memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md).

## Customization

You can customize the agent loop for a project or workflow:

* A [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) defines instructions, available tools, a language model, and optional handoffs for a specific workflow.
* [Agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) give an agent instructions and resources for a specialized task.
* [Hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) run commands at specific points in the agent's workflow, such as before or after a tool runs.

Learn more about [customization concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).

## Related resources

* [Tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md)
* [Agent harnesses and execution environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md)
* [Trust and safety](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md)
