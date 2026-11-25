---
title: "Plan work with agents in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/planning.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Plan work with agents in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning-2.md
---

# Plan work with agents in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/planning.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plan work with agents in VS Code.

Planning helps you clarify requirements, compare approaches, and identify risks before an agent changes your code. Use a separate planning step when the approach is uncertain or a change spans multiple parts of your project. For a small, well-defined edit, you can ask an agent to implement it directly.

You can create and review a plan in either the Chat view or the Agents window. For a dedicated planning workflow, use the Plan agent (/plan) . The agent researches your project, asks clarifying questions, and creates a plan for you to review before implementation.

This article walks you through creating a plan with Copilot, reviewing and refining it, and choosing whether to implement it or save it for later. It also covers the different controls for planning in a Local harness session feature(local-harness).

For an end-to-end example, follow the guide to [add a feature to an existing project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md), from defining requirements to reviewing the tested change.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Plan a feature with agents">
Use Copilot to create and review an implementation plan before changing code.

* Start planning

</div>

## How to plan a task

[Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) before you begin. You can plan from either the Chat view or the Agents window.

The following steps use the Copilot harness. Learn more about [choosing an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. Start a session for your project.

1. Open the Session Target control and choose Copilot.

1. Enter /plan followed by the outcome you want, any constraints, and how you will verify success. For example:

    ```prompt
    /plan Add pagination to this project's product-list API.
    Follow the existing API conventions and preserve the behavior of requests
    that don't specify pagination. Include tests for invalid parameters,
    empty results, and compatibility with existing clients.
    Identify decisions I need to make before implementation.
    ```

1. Answer the agent's clarifying questions as it researches your project. For example, agree on a pagination approach and defaults before it finalizes the plan. If you're unsure, ask it to recommend an approach and explain the tradeoffs.

The agent presents a plan with implementation steps, relevant files, and verification steps. An illustrative outline for the pagination task is:

* Add optional pagination parameters using the API's existing validation patterns.
* Apply pagination when requested, preserving the response format and behavior for existing clients.
* Add tests for valid and invalid parameters, empty results, and requests without pagination.
* Run the API test suite and verify that existing clients still receive the expected results.

Your actual plan should identify the files and code patterns in your project, not just list generic tasks.

## Ask the current agent to plan

For a discussion of an approach, you can ask the current agent for a plan without explicitly selecting Plan mode:

```prompt
Research how to add pagination to this project's product-list API.
Propose an implementation plan and identify compatibility risks.
Do not change project files. Wait for my approval before implementing.
```

This request guides the agent's behavior but does not change the session's permissions. Select Plan mode or use /plan when you want to start the dedicated workflow explicitly.

## Research before planning (Preview)

When you need a detailed Markdown report with citations before choosing an approach, use the built-in research agent in a [Copilot harness session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). In VS Code Insiders, enter /research <topic> to gather findings from your codebase, relevant GitHub repositories, and the web.

For research that feeds directly into an implementation plan, use the Plan agent. For focused research that returns results to the current conversation, use [subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).
