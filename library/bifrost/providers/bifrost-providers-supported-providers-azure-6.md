---
title: "Azure: Authentication Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: Authentication Configuration."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-7.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: Authentication Configuration.

## Authentication Configuration

Azure uses custom endpoint and deployment configuration:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "azure/gpt-4-deployment",
>     "messages": [{"role": "user", "content": "Hello"}],
>     "deployment": "my-gpt4-deployment",
>     "endpoint": "https://my-org.openai.azure.com"
>   }' \
>   -H "api-key: YOUR_AZURE_API_KEY"
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Azure,
>     Model:    "gpt-4",
>     Input:    messages,
>     Params: &schemas.ChatParameters{
>         ExtraParams: map[string]interface{}{
>             "deployment": "my-gpt4-deployment",
>             "endpoint": "https://my-org.openai.azure.com",
>         },
>     },
> })
> ```

## Key Configuration

Azure supports three authentication methods: Managed Identity (DefaultAzureCredential), Entra ID (Service Principal), and Direct (API Key). Precedence: Entra ID (if configured) → API key (if value set) → DefaultAzureCredential.

#### Managed Identity / DefaultAzureCredential

If no API key and no Entra ID credentials are provided, Bifrost automatically uses DefaultAzureCredential, which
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

If you set client_id, client_secret, and tenant_id, Azure Entra ID authentication will be used with priority over API key authentication.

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

Required Azure Roles:

* For OpenAI models: Cognitive Services OpenAI User
* For Anthropic models: Cognitive Services AI Services User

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

Configuration Details:

## Key Configuration (cont. 1)

* endpoint - Azure OpenAI resource endpoint (required)
* client_id - Azure Entra ID client ID (optional, for Service Principal auth)
* client_secret - Azure Entra ID client secret (optional, for Service Principal auth)
* tenant_id - Azure Entra ID tenant ID (optional, for Service Principal auth)
* scopes - OAuth scopes for token requests (default: ["https://cognitiveservices.azure.com/.default"])
* use_speech_endpoints - Send speech and transcription requests to Azure AI Speech (optional, default false; an alias can override it)
* use_voice_live_endpoints - Send realtime WebSocket sessions to Azure Voice Live (optional, default false; an alias can override it)
* aliases - Map of model names to Azure deployment IDs (optional, set at key level)
* allowed_models - List of allowed models to use from this key (optional)

## Deployment Selection

Deployments can be specified at three levels (in order of precedence):

1. Per-request (highest priority)

   ```json theme={null}
   { "deployment": "custom-deployment" }
   ```

2. Key configuration

   ```json theme={null}
   { "aliases": { "gpt-4": "my-gpt4-deployment" } }
   ```

3. Model name (lowest priority, if no deployment specified)
   Model name is used as deployment ID directly
