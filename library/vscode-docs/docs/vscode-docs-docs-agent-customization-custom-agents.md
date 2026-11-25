---
title: "Custom agents in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agents in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-2.md
---

# Custom agents in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agents in VS Code.

Custom agents combine instructions, tools, and an optional language model into a reusable configuration for a specific role, such as planning or code review. Switch to a custom agent instead of repeating the same instructions and selecting tools for every conversation.

Start with one recurring task where the default agent needs more specific guidance. This article walks through creating a code review agent, checking its results, and refining it before sharing it with your team. For file locations, syntax, and harness-specific options, see the [Custom agent file reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).

## When to use a custom agent

Create a custom agent when a recurring role needs its own instructions, tools, or output format. For example:

* Review code against your team's criteria with reading and search tools.
* Investigate how a feature works and return findings with file references.
* Produce implementation plans that follow your team's required structure.

You don't need a custom agent for every task. Use the [built-in planning workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) if it already meets your needs. Put project-wide conventions in [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md), and put one-time requirements in your prompt. For reusable workflows with supporting scripts or resources, consider an [agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md).

See the [customization building blocks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md) if you're unsure which option fits.

## Reuse an agent from a plugin

Before creating a custom agent, [browse customization marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for a plugin that includes the role you need.

1. Select a plugin and review its included agents, instructions, tools, and setup requirements. Confirm that it supports your intended harness.
1. [Install the plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) and complete its setup.
1. Select the agent in chat if it supports user invocation, or use it as a [subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md) as intended by the publisher.
1. Try a representative task and review the agent's response and tool calls before relying on it.

Manage the installation through the [Plugins section](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Create your own agent when you need a role or configuration that the available plugins don't provide.
