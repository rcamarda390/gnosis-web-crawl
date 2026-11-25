---
title: "AI language models in VS Code: Organization-managed model defaults"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Organization-managed model defaults."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-3.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Organization-managed model defaults.

## Organization-managed model defaults

Your organization can set the starting model for new conversations in both the editor and the Agents window. The model picker marks the organization's choice as Org default, and the Settings editor shows an indicator for setting(chat.defaultModel) with a Managed by organization explanation.

The managed default takes precedence over your saved model preference for new conversations, but you can still select another available model for the current conversation. Existing conversations keep their model. Your saved preference is preserved and applies to new conversations again when the managed default is removed.

For administrator configuration, see [Set managed model defaults](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Configure thinking effort and context size

Some models support configurable thinking effort, context size, and other parameters.These control how much reasoning the model applies to each request, and how much context the model can consider at once. For background on thinking and reasoning, see [Thinking and reasoning](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

By default, VS Code sets recommended effort levels and has adaptive reasoning enabled, where the model dynamically determines how much to think based on the complexity of each request. For most use cases, the default configuration works well.

> [!TIP]
> Higher thinking effort produces more thinking tokens, which increases [AI credit](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) consumption. Only increase thinking effort for genuinely complex tasks. Learn more about [optimizing AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

To configure model parameters:

1. Open the model picker in the chat input field and select a reasoning model.

1. Select the > arrow that appears next to the model name to open the model configuration submenu.

    > [!NOTE]
    > Non-reasoning models, such as GPT-4.1 and GPT-4o, do not show the thinking effort option in the model configuration submenu.

1. Select an effort level.

Screenshot showing the model configuration submenu, with different effort levels and context size options.

The model configuration is remembered per session, so revisiting an earlier session keeps the same effort level and context size it was using. New conversations start from the effort level and context size you last set for that model.

> [!NOTE]
> The setting(github.copilot.chat.anthropic.thinking.effort) and setting(github.copilot.chat.responsesApiReasoningEffort) settings are deprecated. Configure thinking effort directly from the language model picker.

## Use auto model selection

With auto model selection, VS Code evaluates task complexity and real-time model availability to route each request to the optimal model. For background on how auto model selection works, see [Auto model selection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

To use auto model selection, select Auto from the model picker in chat.

In [Copilot harness sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), Copilot Fusion replaces Auto when dynamic Auto tiers are enabled and the service offers a Fusion tier your account can run. If the picker shows Copilot Fusion, follow the Fusion instructions instead.

Use Optimize for, when available, to choose a tier that matches your priorities. The offered tiers depend on the service and can include:

* Efficiency favors lower AI credit consumption.
* Balance balances capability and credit consumption.
* Intelligence favors more capable models for complex tasks.

Your organization can set a starting tier for new chats. The managed tier appears as Default in the Optimize for menu, but you can still choose a different tier. An explicit choice is preserved when the managed default changes or is removed.

You can see which model is used for generating a response by hovering over the chat response.

Screenshot of a chat response, showing the selected model on hover.
