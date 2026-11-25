---
title: "Set up a context engineering flow in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up a context engineering flow in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-2.md
---

# Set up a context engineering flow in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up a context engineering flow in VS Code.

This guide shows you how to set up a context engineering workflow in VS Code using custom instructions, custom agents, and prompt files. The customization concepts apply to both the Local and Copilot agent harnesses. The runnable workflow in this guide uses the Local harness feature(local-harness) in the Chat view because it includes a prompt file and a custom agent handoff.

Context engineering is a systematic approach to providing AI agents with targeted project information to improve the quality and accuracy of generated code. By curating essential project context through custom instructions, implementation plans, and coding guidelines, you enable AI to make better decisions, improve accuracy, and maintain persistent knowledge across interactions.

> [!TIP]
> VS Code chat provides a [built-in plan agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) to help you create detailed implementation plans before starting complex coding tasks. If you don't want to create a custom planning workflow, you can use the plan agent to generate implementation plans quickly.

## Prerequisites

Use your own repository for this workflow. Before you start:

* Open the repository root as a folder or workspace in VS Code. The workflow stores shared customization files under .github.
* Open the Chat view and select Local feature(local-harness) from the Session Target control. Run the prompts and handoffs in this view.
* Set up the repository's development environment, including its dependencies and test commands, before you ask the agent to implement a plan.

If you use another harness, follow the guidance for [reusing customizations across harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) to adapt the workflow. For example, use an [agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) instead of the prompt file in this guide.

## Context engineering workflow

The high-level workflow for context engineering in VS Code consists of the following steps:

1. Curate project-wide context: use custom instructions to include relevant documentation (for example, architecture, design, contributor guidelines) as context to all agent interactions.
1. Generate implementation plan: create a planning persona by using a custom agent and a prompt to generate a detailed feature implementation plan.
1. Generate implementation code: use custom instructions to generate code based on the implementation plan that adheres to your coding guidelines.

As you work through the steps, you can iterate and refine the output with follow-up prompts in the chat.

The following diagram illustrates a context engineering workflow in VS Code:

Diagram that shows the context engineering workflow in VS Code consisting of three main steps.
