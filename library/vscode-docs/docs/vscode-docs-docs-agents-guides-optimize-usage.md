---
title: "Optimize AI credit usage in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Optimize AI credit usage in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage-2.md
---

# Optimize AI credit usage in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Optimize AI credit usage in VS Code.

Each GitHub Copilot plan includes a monthly allowance of [AI credits](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals). Different actions consume credits at different rates, based on the model and the number of tokens processed. This guide covers practical ways to get the most out of your AI credits in Visual Studio Code.

## Choose models based on evidence

The lowest-cost model does not always produce the lowest-cost result. A model that needs retries or creates rework can cost more than a capable model that completes the task reliably. The inverse is also true: not every task requires a complex, reasoning model, and routing simple or repetitive tasks to a lighter model avoids paying for capability you don't need.

Follow the [Compare and choose models guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md) to evaluate Fusion, Auto, or explicit models on representative tasks. Compare correctness, reliability, time, and credit consumption, including retries and corrections. For current model capabilities, see the [AI model comparison table](https://docs.github.com/en/copilot/reference/ai-models/model-comparison).

For a low-maintenance default, use auto model selection to let VS Code route each request to an efficient model based on task complexity, model health, and availability. For repeatable workflows, configure a preferred model in a [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).

The model picker in chat shows cost details in the hover menu, including cost per token type and a generic cost tier label (Low, Medium, High). Use the [Agent Debug Logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) to compare token usage, tool calls, errors, and duration across test runs.

For more information, see [choosing and configuring language models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

## Plan and delegate before you implement

Jumping straight into code generation can waste credits if the approach is wrong. Separate planning, implementation, and review so that each phase uses an appropriate model:

1. Use the [Plan agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) with a capable reasoning model to research the task and create a structured implementation plan.
1. Review and refine the plan before the agent writes code.
1. Divide the approved plan into well-scoped implementation tasks.
1. Delegate those tasks to [custom agents running as subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md). Configure each worker with a cost-effective model, focused instructions, and only the tools it needs.
1. Have the primary agent evaluate the results and resolve work that requires broader context or stronger reasoning.

This coordinator-and-worker pattern keeps the primary agent focused on planning and evaluation while lower-cost models perform bounded tasks. Delegation itself uses tokens, so keep small tasks in the primary session when isolation and a cheaper model would not offset the orchestration overhead.

For more information, see [plan first, then implement](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md).

## Use thinking effort defaults

Thinking effort controls how much reasoning a model applies to each request. Higher effort levels produce more thinking tokens, which increases both latency and credit consumption. VS Code sets default effort levels based on evaluations and has adaptive reasoning enabled, where the model dynamically decides how much to think based on the complexity of each request.

For most tasks, the defaults are sufficient. Only increase thinking effort for genuinely complex problems like architectural planning or multi-step debugging.

For more information, see [configure thinking effort](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).
