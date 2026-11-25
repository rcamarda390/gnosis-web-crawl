---
title: "Language Model Chat Provider API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/language-model-chat-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Chat Provider API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-chat-provider-2.md
---

# Language Model Chat Provider API

> Source: https://code.visualstudio.com/api/extension-guides/ai/language-model-chat-provider.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Chat Provider API.

The Language Model Chat Provider API enables you to contribute your own language models to chat in Visual Studio Code.

> [!NOTE]
> If you are a Copilot Business or Enterprise user, your administrator can disable the Bring Your Own Language Model Key policy in the [Copilot policy settings](https://github.com/settings/copilot/features) on GitHub.com for models provided through this API.

## Overview

The LanguageModelChatProvider interface follows a one-provider-to-many-models relationship, enabling providers to offer multiple models. Each provider is responsible for:

- Discovering and preparing available language models
- Handling chat requests for its models
- Providing token counting functionality

## Language model information

Each language model must provide metadata through the LanguageModelChatInformation interface. The provideLanguageModelChatInformation method returns an array of these objects to inform VS Code about the available models.

```typescript
interface LanguageModelChatInformation {
    readonly id: string;                    // Unique identifier for the model - unique within the provider
    readonly name: string;                  // Human-readable name of the language model - shown in the model picker
    readonly family: string;                // Model family name
    readonly version: string;               // Version string
    readonly maxInputTokens: number;        // Maximum number of tokens the model can accept as input
    readonly maxOutputTokens: number;       // Maximum number of tokens the model is capable of producing
    readonly tooltip?: string;              // Optional tooltip text when hovering the model in the UI
    readonly detail?: string;               // Human-readable text that is rendered alongside the model
    readonly capabilities: {
        readonly imageInput?: boolean;      // Supports image inputs
        readonly toolCalling?: boolean | number; // Supports tool calling
    };
}
```

## Register the provider

1. The first step is to register the provider in your package.json, in the contributes.languageModelChatProviders section. Provide a unique vendor ID and a displayName.

    ```json
    {
        "contributes": {
            "languageModelChatProviders": [
                {
                    "vendor": "my-provider",
                    "displayName": "My Provider"
                }
            ]
        }
    }
    ```

1. Next, in your extension activation function, register your language model provider using the lm.registerLanguageModelChatProvider method.

    Provide the provider ID that you used in the package.json and an instance of your provider class:

    ```typescript
    import * as vscode from 'vscode';
    import { SampleChatModelProvider } from './provider';

    export function activate(_: vscode.ExtensionContext) {
        vscode.lm.registerLanguageModelChatProvider('my-provider', new SampleChatModelProvider());
    }
    ```

1. Optionally, provide a contributes.languageModelChatProviders.managementCommand in your package.json to allow users to manage the language model provider.

    The value of the managementCommand property must be a command defined in the contributes.commands section of your package.json. In your extension, register the command (vscode.commands.registerCommand) and implement the logic for managing the provider such as configuring API keys or other settings.

    ```json
    {
        "contributes": {
            "languageModelChatProviders": [
                {
                    "vendor": "my-provider",
                    "displayName": "My Provider",
                    "managementCommand": "my-provider.manage"
                }
            ],
            "commands": [
                {
                    "command": "my-provider.manage",
                    "title": "Manage My Provider"
                }
            ]
        }
    }
    ```
