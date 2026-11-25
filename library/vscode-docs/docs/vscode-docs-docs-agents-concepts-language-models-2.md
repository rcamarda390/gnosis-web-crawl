---
title: "Understand language models: Thinking and reasoning"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand language models: Thinking and reasoning."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models-3.md
---

# Understand language models

> Source: https://code.visualstudio.com/docs/agents/concepts/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand language models: Thinking and reasoning.

## Thinking and reasoning

Some models use additional computation, often called thinking or reasoning, before producing a response. This can help with tasks that require comparing approaches or working through several dependent steps.

Reasoning can be useful for multi-step debugging, architectural planning, and complex refactoring. For a small edit or straightforward question, extra reasoning might add time and cost without improving the result. It does not remove the need for review.

### Thinking effort

Thinking effort controls how much reasoning a supported model can apply to a request. Higher effort can help with complex problems, but is not a guarantee of higher quality. Lower effort can reduce latency and token usage.

The available effort levels and their default values vary by model and provider. Some models also support *adaptive thinking*, where the model dynamically decides whether and how much to reason based on the complexity of each request, rather than always using a fixed thinking budget.

VS Code sets default effort levels based on evaluations and online performance data, and has adaptive reasoning enabled where supported. For most use cases, the defaults work well without changes.

### Thinking tokens

Models that use thinking tokens spend part of their generation on reasoning rather than the final answer. A visible thinking summary isn't necessarily the full reasoning output. How these tokens affect context limits and billing varies by model and provider.

Learn how to [configure the thinking effort level](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) in VS Code.

## Choose the right model

{% action-card title="Choose models for your tasks" display="sidebar" %}
Start with Fusion, Auto, or an individual model, then evaluate results on your code.

* [Compare and choose models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md)
{% /action-card %}

Each model has different strengths. Some are optimized for speed and work well for quick edits and simple questions. Others have larger context windows or better reasoning capabilities, making them ideal for complex tasks. As a general guideline:

* Fast models are best for quick code edits, boilerplate generation, and straightforward questions.
* Reasoning models excel at complex refactoring, architectural decisions, multi-step debugging, and tasks that require analyzing trade-offs.
* Large context models can accommodate more source material or conversation history. The agent still needs to find and include the relevant information.

You can switch models at any time, based on your needs for a particular task. For a detailed comparison, see [Choosing the right AI model for your task](https://docs.github.com/en/copilot/using-github-copilot/ai-models/choosing-the-right-ai-model-for-your-task) in the GitHub Copilot documentation.

For a practical workflow, [compare and choose models for your coding tasks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md) using Fusion, Auto, or individual models.

## Auto model selection

Auto model selection in GitHub Copilot selects a model for each request based on task complexity and model availability. Use Auto when you want the service to make that choice rather than selecting a model yourself.

In [Copilot harness sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), the same routing entry can appear as Copilot Fusion instead of Auto, depending on your settings and the tiers offered to your account. Fusion adds multi-model orchestration alongside single-model routing.

Auto selects from multiple models and respects your organization's [model access settings](https://docs.github.com/en/copilot/how-tos/use-ai-models/configure-access-to-ai-models). Auto won't select models excluded by administrator policies or models restricted by data-residency policies.

For more details, see [About Copilot auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection) in the GitHub documentation.
