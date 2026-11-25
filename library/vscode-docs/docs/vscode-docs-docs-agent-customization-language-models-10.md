---
title: "AI language models in VS Code: Add a custom endpoint model (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Add a custom endpoint model (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-11.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Add a custom endpoint model (cont. 2).

## Add a custom endpoint model (cont. 2)

| Property | Description |
|----------|-------------|
| vendor | Must be customendpoint to use the Custom Endpoint provider. |
| apiKey | The API key used to authenticate requests. Store the key securely by using an input variable, for example "apiKey": "${input:myApiKey}", instead of committing a raw key. |
| apiType | _(Optional)_ Default API type for all models in the provider: chat-completions (default), responses, or messages. Override it per model with the model-level apiType. |
| url | _(Optional)_ Base URL used to discover models automatically. When set, VS Code queries the endpoint for the list of available models instead of using the models array. Omit it to configure models explicitly with the models array. |

In addition to the common model properties the Custom Endpoint provider supports the following model-level properties:

## Add a custom endpoint model (cont. 3)

| Property | Description |
|----------|-------------|
| apiType | _(Optional)_ Override the API type for this model (chat-completions, responses, or messages). Defaults to the provider-level apiType, or is inferred from the url when neither is set. |
| contextWindow | _(Optional)_ The model's full context window (input + output) in tokens, for example 1000000 for a 1M-token model. When set, you can omit maxInputTokens and VS Code derives it as contextWindow - maxOutputTokens. |
| modelOptions | _(Optional)_ An object of request parameters sent with every request to the model, such as temperature and top_p. For example, "modelOptions": { "temperature": 0.2 }. |
| requestHeaders | _(Optional)_ An object of additional HTTP headers to include with requests to this model, for example to authenticate through a gateway or vanity domain. See Custom authentication headers below. |
| statefulResponses | _(Optional)_ Whether the Responses API server retains prior responses. Defaults to true. Set to false for stateless servers to send full conversation history with each request. Applies only to the Responses API. See Stateful Responses API endpoints below. |

##### Endpoint URL resolution

The url you provide for a model is resolved based on its API type:

* If the URL already contains an explicit API path (/chat/completions, /responses, or /messages), it is used as-is.
* Otherwise, VS Code appends the path for the model's API type. If the URL doesn't already end in a version segment such as /v1, VS Code inserts /v1 first. For example, with the Responses API type, https://my-host.example.com resolves to https://my-host.example.com/v1/responses.

To avoid ambiguity, provide the full endpoint URL including the API path, as shown in the examples.

##### Stateful Responses API endpoints
