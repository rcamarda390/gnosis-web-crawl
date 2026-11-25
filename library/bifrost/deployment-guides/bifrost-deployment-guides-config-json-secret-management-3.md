---
title: "Secret Management: Configuration (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Configuration (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management-4.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Configuration (cont. 4).

## Configuration (cont. 4)

> > If VAULT_TOKEN is set in the environment and no token, AppRole, or Kubernetes role is configured, Bifrost inherits it automatically. Useful with Vault Agent injection.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "hashicorp-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "hashicorp": {
> >         "address": "https://vault.internal:8200"
> >       }
> >     }
> >   }
> > }
> > ```
>
> #### HashiCorp fields
>
> | Field | Required | Description |
> | - | - | - |
> | address | No | Vault server URL. Reads VAULT_ADDR env var if unset. |
> | token | No | Vault token. |
> | namespace | No | Vault namespace (HCP Vault / Vault Enterprise). |
> | mount_path | No | KV v2 mount path. Defaults to secret. |
> | role_id | No | AppRole role ID. Must be set together with secret_id. |
> | secret_id | No | AppRole secret ID. Must be set together with role_id. |
> | kubernetes_role | No | Vault role for Kubernetes auth. Setting it enables login with the pod's service account token. |
> | kubernetes_mount_path | No | Mount path of the Kubernetes auth method, without the auth/ prefix. Defaults to kubernetes. |
> | kubernetes_token_path | No | Path to the service account token file. Defaults to /var/run/secrets/kubernetes.io/serviceaccount/token. |
>
> Minimum Vault policy for read_only:
>
> ```hcl theme={null}
> path "secret/data/bifrost/*" {
>   capabilities = ["read"]
> }
> path "secret/metadata/bifrost/*" {
>   capabilities = ["list"]
> }
> ```
>
> Add create, update, and delete on both paths for read_and_write.

## Configuration (cont. 5)

> [tab] Azure Key Vault
>
> With client_id and client_secret set, Bifrost authenticates as that service principal. Otherwise it uses DefaultAzureCredential (Workload Identity, a managed identity, or AZURE_* environment variables). With Workload Identity, keep AZURE_CLIENT_SECRET out of the pod environment, since it takes precedence over the federated token. See [Secret Management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) for the Azure-side setup.
>
> > [tab] Workload / managed identity (recommended)
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "azure-key-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "azure": {
> >         "vault_url": "https://my-bifrost-kv.vault.azure.net"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Service principal
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "azure-key-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "azure": {
> >         "vault_url": "https://my-bifrost-kv.vault.azure.net",
> >         "tenant_id": "env.AZURE_TENANT_ID",
> >         "client_id": "env.AZURE_CLIENT_ID",
> >         "client_secret": "env.AZURE_CLIENT_SECRET"
> >       }
> >     }
> >   }
> > }
> > ```
> >
> > client_id and client_secret must be set together, and tenant_id is required with them.
>
> #### Azure fields
>
> | Field | Required | Description |
> | - | - | - |
> | vault_url | Yes | Key Vault URI, for example https://<vault-name>.vault.azure.net. Must be https. |
> | tenant_id | No | Microsoft Entra tenant ID. Required when client_id and client_secret are set. |
> | client_id | No | Service principal client ID. Must be set together with client_secret. |
> | client_secret | No | Service principal client secret. Must be set together with client_id. |
>
