---
title: "AI language models in VS Code: Add a model provider extension"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Add a model provider extension."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-10.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Add a model provider extension.

## Add a model provider extension

You can install extensions from the Visual Studio Marketplace that add language model providers to VS Code. These extensions can provide access to additional cloud-hosted or locally running models. For example, the Foundry Toolkit for VS Code extension provides access to Foundry's local and cloud-hosted models.

To add a model provider extension:

1. Open the Language Models editor by selecting Manage Language Models (gear icon) from the language model picker or via the Chat: Manage Language Models command from the Command Palette.

1. Select Install Model Providers.

    VS Code opens the Extensions view, filtered to language model provider extensions. Alternatively, open the Extensions view and search for @tag:language-models.

1. Select Install to install the extension, for example, [Foundry Toolkit for VS Code](https://aka.ms/AIToolkit).

1. Follow the extension's setup instructions to configure model access.

1. The extension's models appear in the model picker in chat and in the Language Model editor. If the models don't appear, reload VS Code.

## Add a custom endpoint model

> [!NOTE]
> It replaces the deprecated OpenAI Compatible provider and supports additional API types. The setting(github.copilot.chat.customOAIModels) setting is deprecated.

The Custom Endpoint provider lets you connect any compatible API endpoint to chat in VS Code. It supports three API types, which you can select per provider or per model: Chat Completions, Responses, and the Anthropic Messages API. This makes it a good fit for self-hosted models, enterprise gateways, and providers that aren't available as a built-in provider.

To add a model with the Custom Endpoint provider:

1. Open the Language Models editor by selecting Manage Language Models (gear icon) from the language model picker or via the Chat: Manage Language Models command from the Command Palette.

1. Select Add Models, and then select Custom Endpoint from the list.

1. Enter a group name for the models. This is the grouping label shown in the model picker and Language Models editor.

    You can change the group name later from the Language Models editor if needed.

1. Enter a display name and API key for the endpoint.

1. Select the API type: Chat Completions, Responses, or Messages. Make sure the model supports this API type.

1. VS Code opens a chatLanguageModels.json file where you can configure the model details. Update the model properties and save the file. See the Custom Endpoint configuration reference for details on the configuration properties.

    The following example shows a Messages API configuration for an Anthropic endpoint:

## Add a custom endpoint model (cont. 1)

    ```json
    [
      {
        "name": "Anthropic",
        "vendor": "customendpoint",
        "apiKey": "${input:anthropicApiKey}",
        "apiType": "messages",
        "models": [
          {
            "id": "claude-sonnet-4-6",
            "name": "Claude Sonnet 4.6",
            "url": "https://api.anthropic.com/v1/messages",
            "toolCalling": true,
            "vision": true,
            "maxInputTokens": 200000,
            "maxOutputTokens": 64000
          }
        ]
      }
    ]
    ```

1. After configuring the model, select it from the model picker in chat.

    > [!TIP]
    > If the model you added does not immediately appear in the model picker, restart VS Code.

#### Custom Endpoint configuration reference

The Custom Endpoint provider supports all of the common model configuration properties, plus additional provider-level and model-level properties described in this section. The provider-level properties are set on the provider object, and the model-level properties are set on each entry of the models array. When a property is set on both levels, the model-level value takes precedence.

Provider-level properties (in addition to the common provider properties):
