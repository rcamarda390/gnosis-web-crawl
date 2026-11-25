---
title: "AI language models in VS Code: Manage language models"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Manage language models."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-8.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Manage language models.

## Manage language models

You can use the language models editor to view all available models, choose which models are shown in the model picker, and add more models by adding from built-in providers or from extension-provided model providers.

To open the Language Models editor, open the model picker in the Chat view and select Manage Language Models (gear icon) or run the Chat: Manage Language Models command from the Command Palette. The Language Models editor opens by default in a [modal overlay](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) on top of the editor area.

Screenshot that shows the Language Models editor.

The editor lists all models available to you, showing key information such as the model capabilities, context size, billing details, and visibility status. By default, models are grouped by provider, but you can also group them by visibility.

You can search and filter models by using the following options:

* Text search with the search box
* Provider: @provider:"OpenAI"
* Capability: @capability:tools, @capability:vision, @capability:agent
* Visibility: @visible:true/false

## Customize the model picker

You can customize which models are shown in the model picker by changing the visibility status of models in the Language Models editor. You can show or hide models from any provider.

Hover over a model in the list and select the eye icon to show or hide the model in the model picker.

Screenshot that shows the Language Models editor with the eye icon to show or hide models in the model picker.

## Pin favorite models

Pin models to keep them in a fixed position at the top of the model picker. Pinned models appear in a dedicated Pinned section and don't shift around as you use other models.

To pin or unpin a model:

1. Open the model picker in the chat input field.

1. Hover over a model and select the pin icon to add it to the Pinned section.

1. To unpin a model, hover over it in the Pinned section and select the unpin icon.

## Bring your own language model key

Bring Your Own Key (BYOK) lets you connect to any compatible model provider while still using the VS Code chat experience and tools. You can use BYOK to access models from other providers, to run models locally, or to use models that are not yet available as built-in options in VS Code.

In [Local harness sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) feature(local-harness), BYOK models work without signing into a GitHub account and without a Copilot plan. This lets you use AI chat features with your own models, including offline scenarios with local models such as Ollama.

> [!NOTE]
> To use supported BYOK models in Copilot harness sessions in the Chat view or [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), enable setting(chat.agentHost.byokModels.enabled) feature(agent-host-byok-models). For sign-in requirements, see [Agents window accounts and provider credentials](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md).

To use provider credentials with the Anthropic Claude or OpenAI Codex harness instead, follow that [harness's setup requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Adding a model here does not configure authentication for every harness.

You can also use these models to override the models used for utility tasks in VS Code (such as title generation and intent detection).

> [!NOTE]
> Some features still require a GitHub account: semantic search, inline suggestions (code completions), and features that rely on embeddings. BYOK applies to the chat experience and utility tasks only.

VS Code provides different options to add more language models:

* Built-in providers: The provider you want is already listed (Azure, Anthropic, Gemini, OpenAI, and others).

* Extensions: A marketplace extension provides the model, for example AI Toolkit for local models.
