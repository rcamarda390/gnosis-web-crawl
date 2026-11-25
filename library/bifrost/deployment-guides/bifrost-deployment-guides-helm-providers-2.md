---
title: "Provider Setup: Provider Setup (continued 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: Provider Setup (continued 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-3.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: Provider Setup (continued 2).

## Provider Setup (continued 2)

>         max_conns_per_host: 5000
> ```
>
> Optional - price from Bifrost's catalog instead of the provider-reported cost
>
> ```yaml theme={null}
> bifrost:
>   providers:
>     openai:
>       ignore_provider_cost: true   # ignore usage.cost; use model pricing and pricing overrides
> ```
>
> ignore_provider_cost is accepted on every provider block (and on bifrost.governance.providers[]), and renders into providers.<name>.ignore_provider_cost.

> [tab] Anthropic
>
> ### Anthropic
>
> ```bash theme={null}
> kubectl create secret generic anthropic-credentials \
>   --from-literal=api-key-1='sk-ant-your-primary-key' \
>   --from-literal=api-key-2='sk-ant-your-secondary-key'
> ```
>
> ```yaml theme={null}
> # anthropic-values.yaml
> image:
>   tag: "v1.4.11"
>
> bifrost:
>   providers:
>     anthropic:
>       keys:
>         - name: "anthropic-primary"
>           value: "env.ANTHROPIC_KEY_1"
>           weight: 1
>           models: ["*"]
>         - name: "anthropic-secondary"
>           value: "env.ANTHROPIC_KEY_2"
>           weight: 1
>           models: ["*"]
>
>   providerSecrets:
>     anthropic-key-1:
>       existingSecret: "anthropic-credentials"
>       key: "api-key-1"
>       envVar: "ANTHROPIC_KEY_1"
>     anthropic-key-2:
>       existingSecret: "anthropic-credentials"
>       key: "api-key-2"
>       envVar: "ANTHROPIC_KEY_2"
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f anthropic-values.yaml
> ```
>
> Override Anthropic beta headers (optional):
>
> ```yaml theme={null}
> bifrost:
>   providers:
>     anthropic:
>       keys:
>         - name: "primary"
>           value: "env.ANTHROPIC_KEY_1"
>           weight: 1
>       network_config:
>         beta_header_overrides:
>           redact-thinking-: true
> ```

## Provider Setup (continued 3)

> [tab] Azure OpenAI
>
> ### Azure OpenAI
>
> Azure requires azure_key_config on every key with endpoint and api_version. Use top-level aliases to map logical model names to Azure deployment names.
>
> Two auth modes are supported:
>
> > [tab] API Key
> >
> > Step 1 - Create secret
> >
> > ```bash theme={null}
> > kubectl create secret generic azure-credentials \
> >   --from-literal=api-key='your-azure-openai-api-key' \
> >   --from-literal=endpoint='https://your-resource.openai.azure.com'
> > ```
> >
> > Step 2 - Values file
> >
> > ```yaml theme={null}
> > # azure-apikey-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > bifrost:
> >   providers:
> >     azure:
> >       keys:
> >         - name: "azure-primary"
> >           value: "env.AZURE_API_KEY"
> >           weight: 1
> >           models: ["gpt-4o", "gpt-4o-mini", "text-embedding-3-small"]
> >           azure_key_config:
> >             endpoint: "env.AZURE_ENDPOINT"
> >             api_version: "2024-10-21"
> >           aliases:
> >             gpt-4o: "gpt-4o-prod"
> >             gpt-4o-mini: "gpt-4o-mini-prod"
> >             text-embedding-3-small: "embeddings-prod"
> >
> >   providerSecrets:
> >     azure-api-key:
> >       existingSecret: "azure-credentials"
> >       key: "api-key"
> >       envVar: "AZURE_API_KEY"
> >     azure-endpoint:
> >       existingSecret: "azure-credentials"
> >       key: "endpoint"
> >       envVar: "AZURE_ENDPOINT"
> > ```
> >
> > Step 3 - Install
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f azure-apikey-values.yaml
> > ```
>
> > [tab] Managed Identity / Workload Identity
> >
> > When value is empty, Bifrost uses DefaultAzureCredential - which automatically resolves credentials from:
> >
> > * AKS Workload Identity (recommended for production)
> > * Azure VM managed identity
> > * az login (developer machines)
> >
> > Step 1 - Annotate the service account (AKS Workload Identity)
> >
> > ```bash theme={null}
