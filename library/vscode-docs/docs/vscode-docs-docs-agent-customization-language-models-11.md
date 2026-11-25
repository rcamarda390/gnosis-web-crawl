---
title: "AI language models in VS Code: Add a custom endpoint model (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Add a custom endpoint model (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-10.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-12.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Add a custom endpoint model (cont. 4).

## Add a custom endpoint model (cont. 4)

Responses API models default to statefulResponses: true, sending only new history with previous_response_id. For stateless servers, set statefulResponses to false to omit that ID and send full history, including tool calls and results, avoiding missing-tool-call errors.

For a stateless server, add these properties to its model entry in chatLanguageModels.json:

```json
{
  "apiType": "responses",
  "statefulResponses": false
}
```

This option describes the server's capabilities and does not change its data retention policy. When zeroDataRetentionEnabled is true, statefulResponses is ignored and requests send full conversation history without previous_response_id.

##### Custom authentication headers

By default, the Custom Endpoint provider infers the authentication header from the API type and URL. For the Messages API, it sends x-api-key. For Azure OpenAI URLs, it sends api-key. Otherwise, it sends Authorization: Bearer <apiKey>.

You can override the authentication header with requestHeaders. When you supply a well-known auth header (such as Authorization, api-key, x-api-key, x-goog-api-key, or apikey), VS Code does not also send the default inferred auth header, so the endpoint doesn't receive conflicting credentials.

To keep your API key in secret storage while still using it in a custom header, use the ${apiKey} token in the header value. VS Code replaces it with the configured apiKey at request time:

## Add a custom endpoint model (cont. 5)

```json
[
  {
    "name": "Gateway",
    "vendor": "customendpoint",
    "apiKey": "${input:myApiKey}",
    "models": [
      {
        "id": "my-model",
        "name": "My Model",
        "url": "https://gateway.example.com/v1/chat/completions",
        "toolCalling": true,
        "vision": false,
        "maxInputTokens": 128000,
        "maxOutputTokens": 16000,
        "thinking": true,
        "supportsReasoningEffort": ["low", "medium", "high"],
        "reasoningEffortFormat": "chat-completions",
        "modelOptions": {
          "temperature": 0.2,
          "top_p": 0.9
        },
        "requestHeaders": {
          "Authorization": "Bearer ${apiKey}",
          "Ocp-Apim-Subscription-Key": "my-subscription-key"
        }
      }
    ]
  }
]
```

## Update model provider details

To update the details of a model provider you configured previously:

1. Select Manage Language Models (gear icon) from the language model picker in the Chat view or run the Chat: Manage Language Models command from the Command Palette.

1. In the Language Models editor, select the gear icon next to the model provider you want to update.

Screenshot that shows the model provider Quick Pick, with a gear icon next to the provider name.

1. Update the provider details, such as the API key or endpoint URL.

## Configure models for other features

In addition to the main chat model, you can configure which model is used for inline chat, inline suggestions, Voice Mode, and background utility tasks.

## Change the model for inline chat

You can configure a default language model for editor inline chat. This enables you to use a different model for inline chat than for chat conversations.

To configure the default model for inline chat, use the setting(inlineChat.defaultModel) setting. The setting lists all available models from the model picker.

If you change the model during an inline chat session, the selection persists for the remainder of the session. After you reload VS Code, the model resets to the value specified in the setting(inlineChat.defaultModel) setting.
