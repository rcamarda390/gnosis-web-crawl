---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-5.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 4).

## OAuth-minted keys (oauth_key_config) (cont. 4)

> [tab] Azure OpenAI
>
> ### Azure OpenAI
>
> Azure requires azure_key_config on every key with endpoint. Bifrost uses the Azure OpenAI v1 API — no api_version needed. List your Azure deployment names in models - Bifrost routes requests using the model name as the deployment name. If your deployment names differ from the model names you use in requests, add an aliases map on the key.
>
> > [tab] API Key
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "azure": {
> >       "keys": [
> >         {
> >           "name": "azure-primary",
> >           "value": "env.AZURE_API_KEY",
> >           "models": ["gpt-4o", "gpt-4o-mini"],
> >           "weight": 1.0,
> >           "azure_key_config": {
> >             "endpoint": "env.AZURE_ENDPOINT"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
> >
> > Set environment variables:
> >
> > ```bash theme={null}
> > export AZURE_API_KEY="your-azure-api-key"
> > export AZURE_ENDPOINT="https://your-resource.openai.azure.com"
> > ```
>
> > [tab] Managed Identity / DefaultAzureCredential
> >
> > When value is empty or omitted, Bifrost uses DefaultAzureCredential - which resolves credentials from Workload Identity, VM managed identity, or az login.
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "azure": {
> >       "keys": [
> >         {
> >           "name": "azure-workload-identity",
> >           "value": "",
> >           "models": ["gpt-4o"],
> >           "weight": 1.0,
> >           "azure_key_config": {
> >             "endpoint": "env.AZURE_ENDPOINT"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> Deployment name aliases - when your Azure deployment names differ from the model names in requests, use aliases:
>
> ```json theme={null}
> {
>   "providers": {
>     "azure": {
>       "keys": [
>         {
>           "name": "azure-primary",
>           "value": "env.AZURE_API_KEY",
>           "models": ["gpt-4o"],
>           "weight": 1.0,

## OAuth-minted keys (oauth_key_config) (cont. 5)

>           "aliases": {
>             "gpt-4o": "gpt-4o-prod-deployment"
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
> > aliases values can also be objects, not just plain strings. The object form lets you tag each alias with a canonical model_name (improves pricing/log attribution when the wire ID is opaque), a model_family for routing, and per-alias provider overrides like api_version or endpoint. See [Aliasing Models](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md) for the full schema.
>
> Multi-region failover (two keys, different regions):
>
> ```json theme={null}
> {
>   "providers": {
>     "azure": {
>       "keys": [
>         {
>           "name": "eastus",
>           "value": "env.AZURE_KEY_EAST",
>           "models": ["gpt-4o"],
>           "weight": 1.0,
>           "azure_key_config": {
>             "endpoint": "env.AZURE_ENDPOINT_EAST"
>           }
>         },
>         {
>           "name": "westus",
>           "value": "env.AZURE_KEY_WEST",
>           "models": ["gpt-4o"],
>           "weight": 1.0,
>           "azure_key_config": {
>             "endpoint": "env.AZURE_ENDPOINT_WEST"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
