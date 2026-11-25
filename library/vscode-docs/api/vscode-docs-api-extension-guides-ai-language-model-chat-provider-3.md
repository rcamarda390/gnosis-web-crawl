---
title: "Language Model Chat Provider API: Response parts"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/language-model-chat-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Chat Provider API: Response parts."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-chat-provider.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-chat-provider-2.md
---

# Language Model Chat Provider API

> Source: https://code.visualstudio.com/api/extension-guides/ai/language-model-chat-provider.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Chat Provider API: Response parts.

## Response parts

Your provider can report different types of response parts through the progress callback via the LanguageModelResponsePart type, which can be one of:

- LanguageModelTextPart - Text content
- LanguageModelToolCallPart - Tool/function calls
- LanguageModelToolResultPart - Tool result content

## Getting started

You can get started with a [basic example project](https://github.com/microsoft/vscode-extension-samples/blob/main/chat-model-provider-sample).

## Related content

- [VS Code API Reference](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)
- [Language Model API Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model.md)
* [AI extensibility options](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview.md)
