---
title: "Secret Management: Setup (cont. 6)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Setup (cont. 6)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-5.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Setup (cont. 6).

## Setup (cont. 6)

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

## Setup (cont. 7)

> [tab] Azure Key Vault
>
> Bifrost reads and writes secrets in a single Key Vault. With client_id and client_secret set, it authenticates as that service principal. Otherwise it uses [DefaultAzureCredential](https://learn.microsoft.com/en-us/azure/developer/go/sdk/authentication/credential-chains#defaultazurecredential-overview), which picks up Workload Identity, a managed identity, or the AZURE_* environment variables.
>
> > [tab] Workload / managed identity (recommended)
> >
> > On AKS, enable [Workload Identity](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview), federate a user-assigned managed identity with Bifrost's service account, and label the pod with azure.workload.identity/use: "true". On a VM or App Service, assign a managed identity instead: a system-assigned identity works as-is, and a user-assigned identity also needs AZURE_CLIENT_ID set to its client ID. No credentials go in config.
> >
> > ```bash theme={null}
> > # Managed identity that Bifrost will run as
> > az identity create --name bifrost-kv-identity --resource-group <resource-group>
> >
> > # Trust tokens issued to Bifrost's Kubernetes service account
> > az identity federated-credential create \
> >   --name bifrost \
> >   --identity-name bifrost-kv-identity \
> >   --resource-group <resource-group> \
> >   --issuer "$(az aks show -g <resource-group> -n <cluster> --query oidcIssuerProfile.issuerUrl -o tsv)" \
> >   --subject system:serviceaccount:<namespace>:<service-account> \
> >   --audiences api://AzureADTokenExchange
> >
> > # Let the identity read secrets (use "Key Vault Secrets Officer" for read_and_write)
> > az role assignment create \
> >   --assignee-object-id "$(az identity show -g <resource-group> -n bifrost-kv-identity --query principalId -o tsv)" \
> >   --assignee-principal-type ServicePrincipal \
> >   --role "Key Vault Secrets User" \
> >   --scope "$(az keyvault show -n <vault-name> --query id -o tsv)"
> > ```
> >
