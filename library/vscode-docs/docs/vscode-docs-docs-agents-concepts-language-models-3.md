---
title: "Understand language models: Copilot Fusion"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand language models: Copilot Fusion."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models-4.md
---

# Understand language models

> Source: https://code.visualstudio.com/docs/agents/concepts/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand language models: Copilot Fusion.

## Copilot Fusion

Copilot Fusion is a model orchestration system, not an individual language model. It chooses models and a workflow for your task, so you don't need to coordinate each step yourself. Unlike Auto, which selects one model per request, Fusion can use one model or coordinate multiple models. For example, one model can draft a solution, another can critique it, and the original model can revise it. You receive a single final response.

Consider Fusion for substantial, well-scoped coding tasks where additional review can be worth the extra time and AI credits. Availability depends on your account and organization policies.

Learn how to [use Copilot Fusion](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md). For details about orchestration, see [GitHub Copilot Fusion](https://docs.github.com/en/copilot/concepts/models/copilot-fusion) in the GitHub documentation.

## Model routers

feature(model-routers)

A model router selects from routes you define for recurring work. Each route describes the requests it should handle and the model to use, with optional thinking effort, context size, and guidance for the agent. Unlike Auto or Fusion, which choose models for you, a router uses your own model choices and routing criteria.

Use a router when you already have model preferences for different tasks and want to reuse them. For example, choose a reasoning model for multi-file changes and a faster model for small edits. Routing and guidance are model-driven, not guarantees about the result or its cost.

Model routers are available in VS Code Insiders for Copilot harness sessions. Learn how to [create and use a model router](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

## AI credits and model costs

GitHub Copilot plans use [AI credits](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals) to measure usage. Consumption depends on the model's rates and the tokens processed, not only the number of messages you send. Check your plan for its allowance and usage limits.

Copilot Fusion can use multiple model passes for a task, such as drafting, critique, and revision. Each pass contributes to AI credit consumption, so an orchestrated workflow can take longer and use more credits than a single-model request.

Long context, reasoning, and repeated tool-and-model steps can increase usage. Prompt caching can reduce the cost of processing input reused from an earlier request. A lower-cost model isn't always cheaper for the whole task if it needs more retries or corrective work. For practical guidance, see [optimize AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

## Model access and hosting

Model access determines which account or credentials provide a model and how usage is billed. Model hosting determines where it processes requests. Neither is the same as where the agent edits your code.

You can use models through a GitHub Copilot plan, another account supported by your harness, or your own API key. Supported local models process requests on your machine instead of a hosted provider. Availability, capabilities, and organization restrictions vary by access option and harness.

For example, selecting a Claude-family model through Copilot does not switch to the Claude harness. Learn about [harness and model access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) and [configure model access](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

For Copilot-provided models that run on supported hardware, see [on-device models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) feature(on-device-models). Don't assume that local model execution makes the entire workflow offline: other tools and services can still use the network. See [where information goes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).
