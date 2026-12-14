---
title: "Azure: 2. Azure Entra ID (Service Principal) (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: 2. Azure Entra ID (Service Principal) (cont. 3)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-5.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: 2. Azure Entra ID (Service Principal) (cont. 3).

## 2. Azure Entra ID (Service Principal) (cont. 3)

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Azure:
>         return []schemas.Key{
>             {
>                 Value:  schemas.EnvVar{}, // Leave empty for Service Principal auth
>                 Models: []string{"*"},
>                 Weight: 1.0,
>                 Aliases: schemas.KeyAliases{
>                     "gpt-4o":            "my-gpt4o-deployment",
>                     "gpt-4o-mini":       "my-mini-deployment",
>                     "claude-3-5-sonnet": "my-claude-deployment",
>                 },
>                 AzureKeyConfig: &schemas.AzureKeyConfig{
>                     Endpoint:     *schemas.NewSecretVar(os.Getenv("AZURE_ENDPOINT")),
>                     ClientID:     schemas.NewSecretVar(os.Getenv("AZURE_CLIENT_ID")),
>                     ClientSecret: schemas.NewSecretVar(os.Getenv("AZURE_CLIENT_SECRET")),
>                     TenantID:     schemas.NewSecretVar(os.Getenv("AZURE_TENANT_ID")),
>                     Scopes:       []string{"https://cognitiveservices.azure.com/.default"},
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

Required Azure roles:

* OpenAI models: Cognitive Services OpenAI User
* Anthropic models: Cognitive Services AI Services User

## 3. Direct Authentication (API Key)

Provide the Azure API key in the value field. Use this for simple setups without managed identity or Service Principal.

> [tab] Web UI
>
> Azure API Key authentication setup in the Bifrost Web UI showing API Key, Endpoint, and API Version fields
>
> 1. Navigate to "Model Providers" → "Configurations" → "Azure"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "API Key"
> 4. Set API Key: Your Azure API key
> 5. Set Endpoint: Your Azure OpenAI resource URL
> 6. Configure Aliases: Map model names to deployment IDs
> 7. Save

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "azure"}'
>
> # Step 2: Create a key (API Key auth)
> curl -X POST http://localhost:8080/api/providers/azure/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "azure-api-key",
>     "value": "env.AZURE_API_KEY",
>     "models": ["*"],
>     "weight": 1.0,
>     "aliases": {
>       "gpt-4o": "my-gpt4o-deployment",
>       "gpt-4o-mini": "my-mini-deployment"
>     },
>     "azure_key_config": {
>       "endpoint": "env.AZURE_ENDPOINT"
>     }
>   }'
> ```
>
> > [!NOTE]
> >
> > On v1.4.x, two differences apply: - Pass keys directly in the `POST
> >         /api/providers body - there is no separate /api/providers/{provider}/keys`
> > endpoint. - Move the model mappings from aliases into
> > azure_key_config.deployments.
