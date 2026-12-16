---
title: "Secret Management: Setup (cont. 8)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Setup (cont. 8)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-6.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Setup (cont. 8).

## Setup (cont. 8)

> > Annotate the service account with azure.workload.identity/client-id: <identity client ID>. The webhook then injects AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_FEDERATED_TOKEN_FILE, and AZURE_AUTHORITY_HOST into the pod, and Bifrost picks them up. See the [Helm guide](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management.md) for the matching values.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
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
> >
> > Leave tenant_id unset with Workload Identity: the webhook injects AZURE_TENANT_ID. Setting it overrides that tenant.
> >
> > > [!WARNING]
> > >
> > > DefaultAzureCredential tries environment variables before Workload Identity. If the pod has AZURE_CLIENT_SECRET set together with AZURE_CLIENT_ID and AZURE_TENANT_ID (which the webhook injects), Bifrost authenticates with that client secret instead of the federated token, and Key Vault access fails. Give env vars used for other purposes, such as an [Azure provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md) key, a different name.
>
> > [tab] Service principal
> >
> > Use a client secret for an app registration when managed identities are not available. client_id and client_secret must be set together, and tenant_id is required with them.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "azure-key-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "azure": {
> >         "vault_url": "https://my-bifrost-kv.vault.azure.net",
> >         "tenant_id": "env.AZURE_TENANT_ID",
> >         "client_id": "env.AZURE_CLIENT_ID",

## Setup (cont. 9)

> >         "client_secret": "env.AZURE_CLIENT_SECRET"
> >       }
> >     }
> >   }
> > }
> > ```
>
> #### Azure fields
>
> | Field | Required | Description |
> | - | - | - |
> | vault_url | Yes | Key Vault URI, for example https://<vault-name>.vault.azure.net. Must be https. |
> | tenant_id | No | Microsoft Entra tenant ID. Required when client_id and client_secret are set. |
> | client_id | No | Service principal (app registration) client ID. Must be set together with client_secret. |
> | client_secret | No | Service principal client secret. Must be set together with client_id. |
>
> Required role (Azure RBAC on the vault): Key Vault Secrets User for read_only. Bifrost lists secrets at startup to verify access, and this role covers both reading and listing. For read_and_write, assign Key Vault Secrets Officer, which also covers set, delete, and recover.
>
> If the vault uses access policies instead of Azure RBAC, grant the secret permissions Get and List, plus Set, Delete, and Recover for read_and_write.
>
> Key Vault secret names allow only letters, digits, and -, so reference your own secrets by their exact name. See Azure Key Vault secret names.

## Using vault references

Any secret field in Bifrost that supports env.<VAR> also supports vault.<path>. This covers provider keys, virtual key values, MCP auth headers, plugin credentials, observability tokens, and more. Type the reference directly in the dashboard or set it in config.json.

Provider key field showing vault reference badge

For example, a provider key in config.json:

```json theme={null}
{
  "providers": {
    "openai": {
      "keys": [
        {
          "models": ["gpt-4o", "gpt-4o-mini"],
          "value": "vault.bifrost/providers/openai/key"
        }
      ]
    }
  }
}
```
