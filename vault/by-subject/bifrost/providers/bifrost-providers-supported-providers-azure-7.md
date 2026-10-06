---
title: "Azure: Key Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: Key Configuration."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-6", "bifrost-providers-supported-providers-azure-8"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: Key Configuration.

## Key Configuration

Azure supports three authentication methods: **Managed Identity** (DefaultAzureCredential), **Entra ID** (Service Principal), and **Direct** (API Key). Precedence: Entra ID (if configured) → API key (if `value` set) → DefaultAzureCredential.

#### Managed Identity / DefaultAzureCredential

If no API key and no Entra ID credentials are provided, Bifrost automatically uses `DefaultAzureCredential`, which
detects the auth environment.

```json theme={null}
{
  "aliases": {
    "gpt-4": "my-gpt4-deployment"
  },
  "azure_key_config": {
    "endpoint": "https://your-org.openai.azure.com"
  }
}
```

#### Azure Entra ID (Service Principal)

If you set `client_id`, `client_secret`, and `tenant_id`, Azure Entra ID authentication will be used with priority over API key authentication.

```json theme={null}
{
  "aliases": {
    "gpt-4": "my-gpt4-deployment",
    "gpt-4-turbo": "my-gpt4-turbo-deployment",
    "claude-3": "my-claude-deployment"
  },
  "azure_key_config": {
    "endpoint": "https://your-org.openai.azure.com",
    "client_id": "your-client-id",
    "client_secret": "your-client-secret",
    "tenant_id": "your-tenant-id",
    "scopes": ["https://cognitiveservices.azure.com/.default"]
  }
}
```

**Required Azure Roles**:

* For OpenAI models: `Cognitive Services OpenAI User`
* For Anthropic models: `Cognitive Services AI Services User`

#### Direct Authentication (API Key)

```json theme={null}
{
  "value": "your-azure-api-key",
  "aliases": {
    "gpt-4": "my-gpt4-deployment",
    "gpt-4-turbo": "my-gpt4-turbo-deployment",
    "claude-3": "my-claude-deployment"
  },
  "azure_key_config": {
    "endpoint": "https://your-org.openai.azure.com"
  }
}
```

**Configuration Details**:

## Key Configuration (cont. 1)

* `endpoint` - Azure OpenAI resource endpoint (required)
* `client_id` - Azure Entra ID client ID (optional, for Service Principal auth)
* `client_secret` - Azure Entra ID client secret (optional, for Service Principal auth)
* `tenant_id` - Azure Entra ID tenant ID (optional, for Service Principal auth)
* `scopes` - OAuth scopes for token requests (default: `["https://cognitiveservices.azure.com/.default"]`)
* `aliases` - Map of model names to Azure deployment IDs (optional, set at key level)
* `allowed_models` - List of allowed models to use from this key (optional)

## Deployment Selection

Deployments can be specified at three levels (in order of precedence):

1. **Per-request** (highest priority)

   ```json theme={null}
   { "deployment": "custom-deployment" }
   ```

2. **Key configuration**

   ```json theme={null}
   { "aliases": { "gpt-4": "my-gpt4-deployment" } }
   ```

3. **Model name** (lowest priority, if no deployment specified)
   Model name is used as deployment ID directly

## OpenAI Models

When using OpenAI models (GPT-4, GPT-4 Turbo, GPT-3.5-Turbo, etc.), Bifrost passes through OpenAI-compatible parameters directly.

### Parameter Mapping for OpenAI

All OpenAI-standard parameters are supported. Refer to [OpenAI documentation](/providers/supported-providers/openai) for detailed conversion details.

## Anthropic Models

When using Anthropic models through Azure (Claude 3 family), Bifrost converts requests to Anthropic format.

### Parameter Mapping for Anthropic

All Anthropic-standard parameters are supported with special handling:

* **Reasoning/Thinking**: `reasoning` parameters converted to Anthropic's `thinking` structure
* **System messages**: Extracted and placed in separate `system` field
* **Tool message grouping**: Consecutive tool messages merged

Refer to [Anthropic documentation](/providers/supported-providers/anthropic) for detailed conversion details.

### Special Notes for Azure + Anthropic

* API version automatically set to `2023-06-01` for Anthropic models
* Endpoints use `/anthropic/v1/` paths internally
* Authentication uses `x-api-key` header for Anthropic models
* Minimum reasoning budget: 1024 tokens

## Streaming

Streaming uses OpenAI or Anthropic format depending on model type:

* **OpenAI models**: Standard OpenAI streaming with `chat.completion.chunk` events
* **Anthropic models**: Anthropic streaming format with content blocks

***
