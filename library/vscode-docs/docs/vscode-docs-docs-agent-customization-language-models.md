---
title: "AI language models in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-2.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code.

Visual Studio Code gives you access to multiple built-in language models, each optimized for different tasks. You can switch models for chat, inline suggestions, and utility tasks, and you can add more models by bringing your own API key.

For background on how language models work, their characteristics, and how to choose the right model, see [Language models concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

## Choose how to access models

Start with the account, credentials, or model you already have:

* GitHub Copilot access: [Set up Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md), then choose a model from the providers available through your plan.
* A provider account or harness-specific credentials: Follow the [Anthropic Claude](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) or [OpenAI Codex](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) requirements for that harness. Supported accounts and authentication methods depend on the integration.
* An API key or custom endpoint: Add a model provider in the Language Models editor. This configures model access, not a different harness.
* A locally running model: Add a model provider extension, such as Ollama. Alternatively, check the hardware and sign-in requirements for Copilot-managed on-device models.

The model provides reasoning, the harness coordinates tools and workflow, and the access provider determines authentication and billing. These choices are related, but aren't interchangeable. Compare [harness-specific access options](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) before reusing an account or key.

## Change the model for chat

Different models have different strengths. Use a fast model for quick edits and simple questions, and a reasoning model for complex refactoring, architectural decisions, or multi-step tasks. Depending on the [harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) you are using, the list of available models might differ.

Use the language model picker in the chat input field to change the model for chat conversations and code editing.

Screenshot that shows the model picker in the Chat view.

If the model picker shows Models instead of a model name, open it to check whether workspace trust or sign-in is required. Learn more about [workspace trust and Restricted Mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md).

You can further extend the list of available models by using your own language model API key.

> [!NOTE]
> If you are a Copilot Business or Copilot Enterprise user, your administrator needs to enable certain models for your organization by opting in to Editor Preview Features in the [Copilot policy settings](https://docs.github.com/en/enterprise-cloud@latest/copilot/managing-copilot/managing-github-copilot-in-your-organization/managing-policies-for-copilot-in-your-organization#enabling-copilot-features-in-your-organization) on GitHub.com.

If you're unsure which option to use, follow the [Compare and choose models guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md) to start with Fusion, Auto, or an individual model and evaluate it on your own code.

To compare solutions to the same coding task, use [model comparison](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md) in the Agents window. Run one prompt with multiple models or harnesses, then review the results side by side.
