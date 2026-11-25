---
title: "AI language models in VS Code: How do I enable bring your own model key for Copilot Business or Copilot Enterprise?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: How do I enable bring your own model key for Copilot Business or Copilot Enterprise?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-13.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: How do I enable bring your own model key for Copilot Business or Copilot Enterprise?.

## How do I enable bring your own model key for Copilot Business or Copilot Enterprise?

If you are a Copilot Business or Enterprise user, your organization administrator must enable the Bring Your Own Language Model Key in VS Code policy in the [Copilot policy settings](https://github.com/settings/copilot/features) on GitHub.com. After the policy is enabled, you can use your own API keys to add models, just like individual plan users. For more details, see the [GitHub Copilot documentation](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-your-own-api-keys).

## Can I use locally hosted models with Copilot in VS Code?

You have two options to use locally hosted models in chat:

* BYOK local models: Use bring your own model key (BYOK) with a model provider that supports connecting to a local model. You can use a built-in model provider that supports local models or install an extension from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/search?term=tag%3Alanguage-models&target=VSCode&category=All%20categories&sortBy=Relevance), such as [AI Toolkit for VS Code with Foundry Local](https://aka.ms/AIToolkit). BYOK local models work without a GitHub account, a Copilot plan, or an internet connection.

* On-device models (Experimental): Use a Copilot-managed model that runs on supported NVIDIA hardware. On-device models require GitHub sign-in.

To get the full set of utility features with a BYOK local model, such as title generation and commit messages, configure setting(chat.utilityModel) and setting(chat.utilitySmallModel) to point to the local model.

Currently, you cannot connect to a local model for inline suggestions. VS Code provides an extension API [InlineCompletionItemProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) that enables extensions to contribute a custom completion provider. You can get started with our [Inline Completions sample](https://github.com/microsoft/vscode-extension-samples/blob/main/inline-completions).

> [!NOTE]
> Some features require a GitHub account and internet connectivity: semantic search, inline suggestions (code completions), and features that rely on embeddings. These features are not available through BYOK models.

## Can I use a local model without an internet connection?

Yes, you can use a BYOK local model completely offline. Add a local model provider such as Ollama by using the Chat: Manage Language Models command, select the model in chat, and start using it. To also enable utility features like title generation and commit messages, set setting(chat.utilityModel) and setting(chat.utilitySmallModel) to a local model. Features that depend on the GitHub Copilot service, such as semantic search, inline suggestions, and embeddings, are not available offline.

## Can I use a local model without a Copilot plan?

Yes, you can use BYOK models, including local models, without a Copilot plan and without signing into a GitHub account. Add a model with the Chat: Manage Language Models command and select it in chat. Features that depend on the GitHub Copilot service, such as semantic search, inline suggestions, and embeddings, require a Copilot plan.

## Related resources

* [Language models concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md)
* [Available language models in GitHub Copilot](https://docs.github.com/en/copilot/using-github-copilot/ai-models/changing-the-ai-model-for-copilot-chat?tool=vscode)
* [Choosing the right AI model for your task](https://docs.github.com/en/copilot/using-github-copilot/ai-models/choosing-the-right-ai-model-for-your-task)
* [Security considerations for AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
