---
title: "Compare and choose models for your coding tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/choose-a-model.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Compare and choose models for your coding tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model-2.md
---

# Compare and choose models for your coding tasks

> Source: https://code.visualstudio.com/docs/agents/guides/choose-a-model.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Compare and choose models for your coding tasks.

Choosing the right model can be difficult when you need to balance code quality, response time, and cost. This guide helps you decide when to let Copilot choose models, when to select one yourself, and when to compare results on your own code.

## Choose your path

If you're unsure where to start, use Fusion or Auto for your next task and let it choose the model for you. Choose a different path when you need a specific capability or evidence about which model works better for your tasks.

<div class="card-grid">
    <a class="card" href="#_let-fusion-or-auto-choose">
        <div>
            <p><strong>Let Fusion or Auto choose</strong></p>
            <p>Start coding without hand-selecting a model for each task.</p>
        </div>
    </a>
    <a class="card" href="#_choose-an-individual-model">
        <div>
            <p><strong>Choose an individual model</strong></p>
            <p>Use a particular capability or control the model and its settings.</p>
        </div>
    </a>
    <a class="card" href="#_compare-models-on-your-code-preview">
        <div>
            <p><strong>Compare models side by side</strong></p>
            <p>Try the same task with different models, then choose based on the results.</p>
        </div>
    </a>
</div>

The examples use the [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) first. Available models and Fusion tiers depend on your account and organization policies.

## Let Fusion or Auto choose

Use this path when you want to focus on the task rather than model selection. In a new chat, select Copilot Fusion or Auto from the model picker and send your task.

* Copilot Fusion chooses the best model for the task. It can use one model or coordinate several, such as having one draft a solution and another review it. You receive one final response.

* Auto, when shown, selects one model per request based on task complexity and model availability.

Screenshot of the model picker, showing the Copilot Fusion option.

Start with the recommended configuration. See [Fusion setup and effort levels](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) or [Auto configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) for the available options.

Review the result as you would any AI-generated change. If it meets your needs within your time and credit budget, keep using that approach. Fusion's additional model calls can use more time and AI credits. Compare alternatives if the extra work isn't helping.

If you already prefer different models for recurring tasks, [create a model router](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) feature(model-routers) instead. Routers use your own model choices and routing criteria, with optional guidance for each kind of work. Model routers are available in VS Code Insiders for Copilot harness sessions.

## Choose an individual model

Use this path when you already prefer a model, need a particular capability, or want control over its configuration. Use the [current model comparison reference](https://docs.github.com/en/copilot/reference/ai-models/model-comparison) to find candidates that fit your task:

| Your task or constraint | What to look for |
|---|---|
| Routine edits or short questions | Fast responses and lower usage costs. |
| Difficult debugging, planning, or multi-file changes | Reasoning capabilities, then verify the result on your code. |
| Working from a screenshot or a large amount of context | Support for image input or a context window that fits the material. |

Select the model in the model picker. Start with its recommended thinking effort rather than increasing it for every task. Learn how to [change models and configure their settings](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

If two models both look suitable, use the comparison workflow below to choose based on your work rather than a general ranking.
