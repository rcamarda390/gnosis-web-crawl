---
title: "Language Model Chat Provider API: Implement the provider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/language-model-chat-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Chat Provider API: Implement the provider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-chat-provider.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-chat-provider-3.md
---

# Language Model Chat Provider API

> Source: https://code.visualstudio.com/api/extension-guides/ai/language-model-chat-provider.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Chat Provider API: Implement the provider.

## Implement the provider

A language provider must implement the LanguageModelChatProvider interface, which has three main methods:

- provideLanguageModelChatInformation: returns the list of available models
- provideLanguageModelChatResponse: handles chat requests and streams responses
- provideTokenCount: implements token counting functionality

## Prepare language model information

The provideLanguageModelChatInformation method is called by VS Code to discover the available models and returns a list of LanguageModelChatInformation objects.

Use the options.silent parameter to control whether to prompt the user for credentials or extra configuration:

```typescript
async provideLanguageModelChatInformation(
    options: { silent: boolean },
    token: CancellationToken
): Promise<LanguageModelChatInformation[]> {
    if (options.silent) {
        return []; // Don't prompt user in silent mode
    } else {
        await this.promptForApiKey(); // Prompt user for credentials
    }

    // Fetch available models from your service
    const models = await this.fetchAvailableModels();

    // Map your models to LanguageModelChatInformation format
    return models.map(model => ({
        id: model.id,
        name: model.displayName,
        family: model.family,
        version: '1.0.0',
        maxInputTokens: model.contextWindow - model.maxOutput,
        maxOutputTokens: model.maxOutput,
        capabilities: {
            imageInput: model.supportsImages,
            toolCalling: model.supportsTools
        }
    }));
}
```

## Handle chat requests

The provideLanguageModelChatResponse method handles actual chat requests. The provider receives an array of messages in the LanguageModelChatRequestMessage format and you can optionally convert them to the format required by your language model API (see Message format and conversion).

Use the progress parameter to stream response chunks. The response can include text parts, tool calls, and tool results (see Response parts).

```typescript
async provideLanguageModelChatResponse(
    model: LanguageModelChatInformation,
    messages: readonly LanguageModelChatRequestMessage[],
    options: ProvideLanguageModelChatResponseOptions,
    progress: Progress<LanguageModelResponsePart>,
    token: CancellationToken
): Promise<void> {

    // TODO: Implement message conversion, processing, and response streaming

    // Optionally, differentiate behavior based on model ID
    if (model.id === "my-model-a") {
        progress.report(new LanguageModelTextPart("This is my A response."));
    } else {
        progress.report(new LanguageModelTextPart("Unknown model."));
    }
}
```

## Provide token count

The provideTokenCount method is responsible for estimating the number of tokens in a given text input:

```typescript
async provideTokenCount(
    model: LanguageModelChatInformation,
    text: string | LanguageModelChatRequestMessage,
    token: CancellationToken
): Promise<number> {
    // TODO: Implement token counting for your models

    // Example estimation for strings
    return Math.ceil(text.toString().length / 4);
}
```

## Message format and conversion

Your provider receives messages in the LanguageModelChatRequestMessage format, which you'll typically need to convert to your service's API format. The message content can be a mix of text parts, tool calls, and tool results.

```typescript
interface LanguageModelChatRequestMessage {
    readonly role: LanguageModelChatMessageRole;
    readonly content: ReadonlyArray<LanguageModelInputPart | unknown>;
    readonly name: string | undefined;
}
```

Optionally, convert these messages appropriately for your language model API:

```typescript
private convertMessages(messages: readonly LanguageModelChatRequestMessage[]) {
    return messages.map(msg => ({
        role: msg.role === vscode.LanguageModelChatMessageRole.User ? 'user' : 'assistant',
        content: msg.content
            .filter(part => part instanceof vscode.LanguageModelTextPart)
            .map(part => (part as vscode.LanguageModelTextPart).value)
            .join('')
    }));
}
```
