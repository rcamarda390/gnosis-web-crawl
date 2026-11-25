---
title: "Language Model API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/language-model.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-2.md
---

# Language Model API

> Source: https://code.visualstudio.com/api/extension-guides/ai/language-model.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model API.

The Language Model API enables you to [use the Language Model](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) and integrate AI-powered features and natural language processing in your Visual Studio Code extension.

Use the Language Model API to add model-powered behavior to a [language](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-overview.md) or [debugger](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md) extension, or to an extension [command](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) or [task](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-task-provider.md). For example, a language extension might suggest names during a rename operation. To extend Copilot chat workflows, start with [agent plugins or tools](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview.md) instead of implementing a chat participant.

The process for using the Language Model API consists of the following steps:

1. Build the language model prompt
1. Send the language model request
1. Interpret the response

The following sections provide more details on how to implement these steps in your extension.

To get started, follow the [editor annotations tutorial](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-tutorial.md).

## Build the language model prompt

To interact with a language model, extensions should first craft their prompt, and then send a request to the language model. You can use prompts to provide instructions to the language model on the broad task that you're using the model for. Prompts can also define the context in which user messages are interpreted.

The Language Model API supports two types of messages when building the language model prompt:

- User - used for providing instructions and the user's request
- Assistant - used for adding the history of previous language model responses as context to the prompt

> Note: Currently, the Language Model API doesn't support the use of system messages.

You can use two approaches for building the language model prompt:

- LanguageModelChatMessage - create the prompt by providing one or more messages as strings. You might use this approach if you're just getting started with the Language Model API.
- [@vscode/prompt-tsx](https://www.npmjs.com/package/@vscode/prompt-tsx) - declare the prompt by using the TSX syntax.

You can use the prompt-tsx library if you want more control over how the language model prompt is composed. For example, the library can help with dynamically adapting the length of the prompt to each language model's context window size. Learn more about [@vscode/prompt-tsx](https://www.npmjs.com/package/@vscode/prompt-tsx) or explore the [chat extension sample](https://github.com/microsoft/vscode-extension-samples/tree/main/chat-sample) to get started.

To learn more about the concepts of prompt engineering, we suggest reading OpenAI's excellent [Prompt engineering guidelines](https://platform.openai.com/docs/guides/prompt-engineering).

>Tip: take advantage of the rich VS Code extension API to get the most relevant context and include it in your prompt. For example, to include the contents of the active file in the editor.
