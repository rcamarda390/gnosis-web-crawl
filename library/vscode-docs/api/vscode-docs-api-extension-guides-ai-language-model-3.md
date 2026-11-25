---
title: "Language Model API: Send the language model request (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/language-model.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model API: Send the language model request (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-4.md
---

# Language Model API

> Source: https://code.visualstudio.com/api/extension-guides/ai/language-model.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model API: Send the language model request (cont. 1).

## Send the language model request (cont. 1)

After you select a model, you can send a request to the language model by invoking the [sendRequest](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) method on the model instance. You pass the prompt you crafted earlier, along with any additional options, and a cancellation token.

When you make a request to the Language Model API, the request might fail. For example, because the model doesn't exist, or the user didn't give consent to use the Language Model API, or because quota limits are exceeded. Use LanguageModelError to distinguish between different types of errors.

The following code snippet shows how to make a language model request:

```typescript
try {
    const [model] = await vscode.lm.selectChatModels({ vendor: 'copilot', family: 'gpt-4o' });
    const request = model.sendRequest(craftedPrompt, {}, token);
} catch (err) {
    // Making the chat request might fail because
    // - model does not exist
    // - user consent not given
    // - quota limits were exceeded
    if (err instanceof vscode.LanguageModelError) {
        console.log(err.message, err.code, err.cause);
        if (err.cause instanceof Error && err.cause.message.includes('off_topic')) {
            stream.markdown(vscode.l10n.t('I\'m sorry, I can only explain computer science concepts.'));
        }
    } else {
        // add other error handling logic
        throw err;
    }
}
```

## Interpret the response

After you've sent the request, you have to process the response from the language model API. Depending on your usage scenario, you can pass the response directly on to the user, or you can interpret the response and perform extra logic.

The response ([LanguageModelChatResponse](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)) from the Language Model API is streaming-based, which enables you to provide a smooth user experience. For example, by reporting results and progress continuously when you use the API in combination with the [Chat API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-chat.md).

Errors might occur while processing the streaming response, such as network connection issues. Make sure to add appropriate error handling in your code to handle these errors.

The following code snippet shows how an extension can register a command, which uses the language model to change all variable names in the active editor with funny cat names. Notice that the extension streams the code back to the editor for a smooth user experience.
