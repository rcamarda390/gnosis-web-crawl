---
title: "Azure: 3. Direct Authentication (API Key) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: 3. Direct Authentication (API Key) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-6.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: 3. Direct Authentication (API Key) (cont. 1).

## 3. Direct Authentication (API Key) (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "azure": {
>       "keys": [
>         {
>           "name": "azure-api-key",
>           "value": "env.AZURE_API_KEY",
>           "models": ["*"],
>           "weight": 1.0,
>           "aliases": {
>             "gpt-4o": "my-gpt4o-deployment",
>             "gpt-4o-mini": "my-mini-deployment"
>           },
>           "azure_key_config": {
>             "endpoint": "env.AZURE_ENDPOINT"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> > [!NOTE]
> >
> > On v1.4.x, use deployments inside azure_key_config instead of the
> > top-level aliases field.

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Azure:
>         return []schemas.Key{
>             {
>                 Value:  *schemas.NewSecretVar("env.AZURE_OPENAI_KEY"),
>                 Models: []string{"*"},
>                 Weight: 1.0,
>                 Aliases: schemas.KeyAliases{
>                     "gpt-4o":      "my-gpt4o-deployment",
>                     "gpt-4o-mini": "my-mini-deployment",
>                 },
>                 AzureKeyConfig: &schemas.AzureKeyConfig{
>                     Endpoint: *schemas.NewSecretVar(os.Getenv("AZURE_ENDPOINT")),
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

> [!NOTE]
>
> Authentication precedence: (1) Entra ID if client_id, client_secret,
> and tenant_id are all set; (2) API key if value is non-empty; (3)
> DefaultAzureCredential (managed identity) if neither is provided.

azure_key_config fields:

## 3. Direct Authentication (API Key) (cont. 2)

| Field | Required | Default | Description |
| - | - | - | - |
| endpoint | Yes | - | Azure OpenAI resource endpoint URL |
| client_id | No | - | Entra ID client ID (Service Principal auth) |
| client_secret | No | - | Entra ID client secret (Service Principal auth) |
| tenant_id | No | - | Entra ID tenant ID (Service Principal auth) |
| scopes | No | ["https://cognitiveservices.azure.com/.default"] | OAuth scopes for token requests |
| use_speech_endpoints | No | false | Send speech and transcription requests to Azure AI Speech |
| use_voice_live_endpoints | No | false | Send realtime WebSocket sessions to Azure Voice Live |

Key-level fields:

| Field | Required | Description |
| - | - | - |
| aliases | No | Map model names to Azure deployment IDs (v1.5.0-prerelease2+) |
| value | No | Azure API key (leave empty for Entra ID or managed identity) |
| models | Yes | Models this key can serve; use ["*"] to allow all |

## Beta Headers

For Anthropic models on Azure, Bifrost validates anthropic-beta headers and drops unsupported headers from the request. Azure supports most Anthropic beta features.

Supported: computer-use-*, structured-outputs-*, advanced-tool-use-*, mcp-client-*, prompt-caching-scope-*, compact-*, context-management-*, files-api-*, interleaved-thinking-*, skills-*, context-1m-*, redact-thinking-*

Not supported: fast-mode-*

You can override these defaults per provider via the Beta Headers tab in provider configuration or via [beta_header_overrides](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md). See the full support matrix in the [Anthropic provider docs](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md).

Azure Beta Headers configuration tab showing supported and unsupported Anthropic beta features with override options

## 1. Chat Completions

## Core Parameter Mapping

| Parameter | Azure Handling | Notes |
| - | - | - |
| model | Mapped to deployment_id | Supports version matching and base model matching |
| max_completion_tokens | Direct pass-through | OpenAI models only |
| temperature, top_p | Direct pass-through | Same across all models |
| All other params | Model-specific conversion | Converted per underlying provider (OpenAI/Anthropic) |
