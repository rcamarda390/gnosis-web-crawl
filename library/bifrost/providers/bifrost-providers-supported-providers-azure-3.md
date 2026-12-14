---
title: "Azure: 2. Azure Entra ID (Service Principal)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: 2. Azure Entra ID (Service Principal)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-4.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: 2. Azure Entra ID (Service Principal).

## 2. Azure Entra ID (Service Principal)

Set client_id, client_secret, and tenant_id to authenticate with a Service Principal. This takes priority over API key and managed identity.

> [tab] Web UI
>
> Azure Entra ID (Service Principal) authentication setup in the Bifrost Web UI showing Client ID, Client Secret, Tenant ID, and Endpoint fields
>
> 1. Navigate to "Model Providers" → "Configurations" → "Azure"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "Entra ID (Service Principal)"
> 4. Set Client ID: Your Azure Entra ID client ID
> 5. Set Client Secret: Your Azure Entra ID client secret
> 6. Set Tenant ID: Your Azure Entra ID tenant ID
> 7. Set Endpoint: Your Azure OpenAI resource URL
> 8. Set Scopes (Optional): Override the default OAuth scope (https://cognitiveservices.azure.com/.default). Any configured scopes replace the default entirely - if you customize this field, you must include all required scopes (the default is not automatically added)
> 9. Configure Aliases: Map model names to deployment IDs
> 10. Save

## 2. Azure Entra ID (Service Principal) (cont. 1)

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "azure"}'
>
> # Step 2: Create a key (Service Principal)
> curl -X POST http://localhost:8080/api/providers/azure/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "azure-entra-key",
>     "value": "",
>     "models": ["*"],
>     "weight": 1.0,
>     "aliases": {
>       "gpt-4o": "my-gpt4o-deployment",
>       "gpt-4o-mini": "my-mini-deployment",
>       "claude-3-5-sonnet": "my-claude-deployment"
>     },
>     "azure_key_config": {
>       "endpoint": "env.AZURE_ENDPOINT",
>       "client_id": "env.AZURE_CLIENT_ID",
>       "client_secret": "env.AZURE_CLIENT_SECRET",
>       "tenant_id": "env.AZURE_TENANT_ID",
>       "scopes": ["https://cognitiveservices.azure.com/.default"]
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

## 2. Azure Entra ID (Service Principal) (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "azure": {
>       "keys": [
>         {
>           "name": "azure-entra-key",
>           "value": "",
>           "models": ["*"],
>           "weight": 1.0,
>           "aliases": {
>             "gpt-4o": "my-gpt4o-deployment",
>             "gpt-4o-mini": "my-mini-deployment",
>             "claude-3-5-sonnet": "my-claude-deployment"
>           },
>           "azure_key_config": {
>             "endpoint": "env.AZURE_ENDPOINT",
>             "client_id": "env.AZURE_CLIENT_ID",
>             "client_secret": "env.AZURE_CLIENT_SECRET",
>             "tenant_id": "env.AZURE_TENANT_ID",
>             "scopes": ["https://cognitiveservices.azure.com/.default"]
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
