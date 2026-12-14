---
title: "Azure: 1. Default Credential (System Identity)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: 1. Default Credential (System Identity)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-3.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: 1. Default Credential (System Identity).

## 1. Default Credential (System Identity)

Leave value and all Entra ID fields empty. Bifrost calls azidentity.NewDefaultAzureCredential(nil), which tries credential sources in this order:

1. Environment variables (AZURE_CLIENT_ID + AZURE_CLIENT_SECRET + AZURE_TENANT_ID, or certificate/username variants)
2. Workload Identity (AKS with Workload Identity Federation)
3. Managed Identity (Azure VMs, App Service, AKS, Container Instances)
4. Azure CLI (az login)
5. Azure Developer CLI (azd auth login)

This covers managed identity on Azure infrastructure, workload identity in AKS, and local development via az login. No credentials need to be stored or rotated.

> [tab] Web UI
>
> Azure Default Credential authentication setup in the Bifrost Web UI showing Endpoint and API Version fields with no credential inputs
>
> 1. Navigate to "Model Providers" → "Configurations" → "Azure"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "Default Credential"
> 4. Set Endpoint: Your Azure OpenAI resource URL (e.g., https://your-org.openai.azure.com)
> 5. Configure Aliases: Map model names to deployment IDs (e.g., gpt-4o → my-gpt4o-deployment)
> 6. Save
>
> Ensure the appropriate credential source is available - a managed identity attached to the Azure resource, AZURE_CLIENT_ID/AZURE_CLIENT_SECRET/AZURE_TENANT_ID env vars, or az login for local development.

## 1. Default Credential (System Identity) (cont. 1)

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "azure"}'
>
> # Step 2: Create a key (Default Credential - leave value empty)
> curl -X POST http://localhost:8080/api/providers/azure/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "azure-default-credential",
>     "value": "",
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
> > On v1.4.x, two differences apply:
> >
> > * Pass keys directly in the POST /api/providers body - there is no separate /api/providers/{provider}/keys endpoint.
> > * Replace the top-level aliases with "deployments" inside azure_key_config:
> >
> > ```json theme={null}
> > "azure_key_config": {
> >   "endpoint": "env.AZURE_ENDPOINT",
> >   "deployments": {
> >     "gpt-4o": "my-gpt4o-deployment"
> >   }
> > }
> > ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "azure": {
>       "keys": [
>         {
>           "name": "azure-default-credential",
>           "value": "",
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

## 1. Default Credential (System Identity) (cont. 2)

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Azure:
>         return []schemas.Key{
>             {
>                 Value:  schemas.EnvVar{}, // Leave empty - Bifrost uses DefaultAzureCredential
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
