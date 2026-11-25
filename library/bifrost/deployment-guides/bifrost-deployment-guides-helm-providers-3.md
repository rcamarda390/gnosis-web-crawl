---
title: "Provider Setup: Provider Setup (continued 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: Provider Setup (continued 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-4.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: Provider Setup (continued 4).

## Provider Setup (continued 4)

> > # Associate the Kubernetes service account with your Azure managed identity
> > kubectl annotate serviceaccount bifrost \
> >   azure.workload.identity/client-id="<MANAGED_IDENTITY_CLIENT_ID>"
> > ```
> >
> > ```yaml theme={null}
> > serviceAccount:
> >   annotations:
> >     azure.workload.identity/client-id: "<MANAGED_IDENTITY_CLIENT_ID>"
> > ```
> >
> > Step 2 - Values file
> >
> > ```bash theme={null}
> > kubectl create secret generic azure-config \
> >   --from-literal=endpoint='https://your-resource.openai.azure.com'
> > ```
> >
> > ```yaml theme={null}
> > # azure-msi-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > serviceAccount:
> >   annotations:
> >     azure.workload.identity/client-id: "<MANAGED_IDENTITY_CLIENT_ID>"
> >
> > bifrost:
> >   providers:
> >     azure:
> >       keys:
> >         - name: "azure-workload-identity"
> >           value: ""                          # empty = DefaultAzureCredential
> >           weight: 1
> >           models: ["gpt-4o"]
> >           azure_key_config:
> >             endpoint: "env.AZURE_ENDPOINT"
> >             api_version: "2024-10-21"
> >           aliases:
> >             gpt-4o: "gpt-4o-prod"
> >
> >   providerSecrets:
> >     azure-endpoint:
> >       existingSecret: "azure-config"
> >       key: "endpoint"
> >       envVar: "AZURE_ENDPOINT"
> > ```
> >
> > Step 3 - Install
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f azure-msi-values.yaml
> > ```
>
> Multi-region failover (two deployments, different regions):
>
> ```yaml theme={null}
> bifrost:
>   providers:
>     azure:
>       keys:
>         - name: "eastus"
>           value: "env.AZURE_KEY_EAST"
>           weight: 1
>           azure_key_config:
>             endpoint: "env.AZURE_ENDPOINT_EAST"
>             api_version: "2024-10-21"
>           aliases:
>             gpt-4o: "gpt-4o-eastus"
>         - name: "westus"
>           value: "env.AZURE_KEY_WEST"
>           weight: 1
>           azure_key_config:

## Provider Setup (continued 5)

>             endpoint: "env.AZURE_ENDPOINT_WEST"
>             api_version: "2024-10-21"
>           aliases:
>             gpt-4o: "gpt-4o-westus"
> ```
