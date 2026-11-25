---
title: "AI language models in VS Code: Model configuration reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Model configuration reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-12.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-14.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Model configuration reference.

## Model configuration reference

When you add BYOK model, you can configure the model properties in the chatLanguageModels.json file. The configuration has two levels: provider-level and model-level.

Depending on the provider, some provider and model properties might be required while others are optional. For example, some providers only require an API key and endpoint URL and discover the available models automatically, while others require you to specify the details for each model.

The provider-level properties include:

| Property | Description |
|----------|-------------|
| vendor | The provider of the model, for example azure, openai, customendpoint |
| name | The display name (group name) of the provider shown in the UI. |
| models | _(Optional)_ An array of model configurations provided by this provider. |

Each model in the models array supports the following properties:

## Model configuration reference (cont. 1)

| Property | Description |
|----------|-------------|
| id | Model identifier sent to the API. For example, for Foundry this is the deployment name. |
| name | Display name shown in the model picker. |
| url | Full endpoint URL for the model. |
| apiType | _(Optional)_ Override the API type per model (chat-completions, responses, or messages). Defaults to the provider-level apiType. |
| toolCalling | Set to true if the model supports tool calling. |
| vision | Set to true if the model supports image inputs. |
| maxInputTokens | Maximum number of input tokens the model accepts. Together with maxOutputTokens, this defines the model's context window. |
| maxOutputTokens | Maximum number of output tokens the model generates. Together with maxInputTokens, this defines the model's context window. |
| editTools | _(Optional)_ An array of edit tools the model supports. If not configured, the editor tries multiple edit tools and picks the best one. Possible values: find-replace, multi-find-replace, apply-patch, code-rewrite. |
| thinking | _(Optional)_ Set to true if the model supports thinking capabilities. Defaults to false. |
| streaming | _(Optional)_ Set to true if the model supports streaming responses. Defaults to true. |
| zeroDataRetentionEnabled | _(Optional)_ Set to true if Zero Data Retention (ZDR) is enabled for this endpoint. When enabled, previous_response_id is not sent in requests via the Responses API. Defaults to false. |
| supportsReasoningEffort | _(Optional)_ An array of reasoning effort levels the model accepts (for example, ["low", "medium", "high"]). When set, a Thinking Effort picker is shown in the model picker. Common levels are minimal, low, medium, high. |
| reasoningEffortFormat | _(Optional)_ Body shape used to forward reasoning effort to the model. chat-completions sends a top-level reasoning_effort string, responses sends a nested reasoning.effort object, and messages sends output_config.effort. When unset, the format follows the URL. |

## Model configuration reference (cont. 2)

| Property | Description |
|----------|-------------|
| requestHeaders | _(Optional)_ An object of additional HTTP headers to include with requests to this model. Certain reserved headers (forbidden, forwarding, and internal headers) are not allowed and are ignored if present. |

> [!NOTE]
> The sum of maxInputTokens and maxOutputTokens must not exceed the model's context window. VS Code uses the sum of these two values as the model's total context window, for example to show context usage in the Chat view. Typically, you set maxInputTokens to the model's context window size minus maxOutputTokens. Check your provider's model documentation for the context window size.
