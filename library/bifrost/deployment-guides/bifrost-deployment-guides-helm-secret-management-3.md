---
title: "Secret Management: Configuration (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Configuration (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management-4.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Configuration (cont. 4).

## Configuration (cont. 4)

> [tab] Azure Key Vault
>
> With clientId and clientSecret set, Bifrost authenticates as that service principal. Otherwise it uses DefaultAzureCredential, which picks up AKS Workload Identity, a managed identity, or AZURE_* environment variables.
>
> > [tab] Workload Identity (recommended)
> >
> > Federate a user-assigned managed identity with the chart's service account, then annotate the service account with the identity's client ID and label the pod so the Workload Identity webhook injects the token:
> >
> > ```yaml theme={null}
> > serviceAccount:
> >   create: true
> >   name: bifrost
> >   annotations:
> >     azure.workload.identity/client-id: "<managed-identity-client-id>"
> >
> > podLabels:
> >   azure.workload.identity/use: "true"
> >
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: azure-key-vault
> >       prefix: bifrost
> >       accessMode: read_only
> >       azure:
> >         vaultUrl: https://my-bifrost-kv.vault.azure.net
> > ```
> >
> > The federated credential's subject must be system:serviceaccount:<release-namespace>:bifrost, matching serviceAccount.name. The webhook injects AZURE_CLIENT_ID, AZURE_TENANT_ID, and the projected token into the pod, so leave tenantId, clientId, and clientSecret unset. See [Secret Management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) for creating the identity, federated credential, and role assignment.
> >
> > > [!WARNING]
> > >
> > > Do not set an AZURE_CLIENT_SECRET env var on the Bifrost pod (for example through envFrom for an Azure provider key). DefaultAzureCredential would use it ahead of Workload Identity and Key Vault access would fail.
>
> > [tab] Service principal
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: azure-key-vault
> >       prefix: bifrost
> >       accessMode: read_only
> >       azure:
> >         vaultUrl: https://my-bifrost-kv.vault.azure.net

## Configuration (cont. 5)

> >         tenantId: env.AZURE_TENANT_ID
> >         clientId: env.AZURE_CLIENT_ID
> >         clientSecret: env.AZURE_CLIENT_SECRET
> > ```
> >
> > clientId and clientSecret must be set together, and tenantId is required with them.
>
> #### Azure fields
>
> | Field | Required | Description |
> | - | - | - |
> | vaultUrl | Yes | Key Vault URI, for example https://<vault-name>.vault.azure.net. Must be https. |
> | tenantId | No | Microsoft Entra tenant ID. Required when clientId and clientSecret are set. |
> | clientId | No | Service principal client ID. Must be set together with clientSecret. |
> | clientSecret | No | Service principal client secret. Must be set together with clientId. |
>
> Required role: Key Vault Secrets User for read_only, Key Vault Secrets Officer for read_and_write.
>
> Key Vault secret names allow only letters, digits, and -. Reference your own secrets by their exact name (vault.openai-api-key). A path containing /, _, or . is encoded to a different name, as described in [Azure Key Vault secret names](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md).

## Common fields

These apply regardless of backend:

| Field | Required | Description |
| - | - | - |
| enabled | Yes | Enable vault integration. |
| type | Yes | Backend: aws-secrets-manager, gcp-secret-manager, hashicorp-vault, or azure-key-vault. |
| prefix | No | Path prefix for Bifrost-managed secrets. Defaults to bifrost. |
| accessMode | No | read_only (default) - resolve refs only. read_and_write - also auto-store plaintext values and delete owned secrets on removal. |

Credential fields inside vaultStore (for example token, kubernetesRole, vaultUrl, clientSecret) accept a plain value or an env.<VAR> reference. A vault.<path> reference does not work here, because these fields are read before the vault is connected.

## Using vault references

Once configured, any secret field accepts a vault.<path> reference:

```yaml theme={null}
bifrost:
  providers:
    openai:
      keys:
        - value: vault.bifrost/providers/openai/key
          models:
            - gpt-4o
            - gpt-4o-mini
```
