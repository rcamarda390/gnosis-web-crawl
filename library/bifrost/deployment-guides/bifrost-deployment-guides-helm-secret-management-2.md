---
title: "Secret Management: Configuration (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management-3.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Configuration (cont. 2).

## Configuration (cont. 2)

> [tab] HashiCorp Vault
>
> Bifrost uses the KV v2 secrets engine. Auth is resolved in order: explicit token → AppRole → Kubernetes auth → ambient VAULT_TOKEN env var.
>
> > [tab] Token
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: hashicorp-vault
> >       prefix: bifrost
> >       accessMode: read_only
> >       hashicorp:
> >         address: https://vault.internal:8200
> >         token: env.VAULT_TOKEN
> > ```
>
> > [tab] AppRole
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: hashicorp-vault
> >       prefix: bifrost
> >       accessMode: read_only
> >       hashicorp:
> >         address: https://vault.internal:8200
> >         mountPath: secret
> >         roleId: env.VAULT_ROLE_ID
> >         secretId: env.VAULT_SECRET_ID
> > ```
>
> > [tab] Kubernetes
> >
> > Log in with the Bifrost pod's service account token through Vault's Kubernetes auth method, so no Vault token or AppRole secret is stored in the cluster.
> >
> > ```yaml theme={null}
> > serviceAccount:
> >   create: true
> >   name: bifrost
> >
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: hashicorp-vault
> >       prefix: bifrost
> >       accessMode: read_only
> >       hashicorp:
> >         address: https://vault.internal:8200
> >         kubernetesRole: bifrost
> > ```
> >
> > The Vault role must be bound to the chart's service account and the release namespace:
> >
> > ```bash theme={null}
> > vault write auth/kubernetes/role/bifrost \
> >   bound_service_account_names=bifrost \
> >   bound_service_account_namespaces=<release-namespace> \
> >   token_policies=bifrost-read \
> >   token_ttl=1h
> > ```
> >

## Configuration (cont. 3)

> > Keep serviceAccount.automount: true (the default) so the token is mounted at the default path. See [Secret Management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) for enabling the auth method and the bifrost-read policy.
>
> > [tab] Ambient token
> >
> > If VAULT_TOKEN is set in the environment and no token, AppRole, or Kubernetes role is configured, Bifrost inherits it automatically. Useful with Vault Agent injection.
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: hashicorp-vault
> >       prefix: bifrost
> >       accessMode: read_only
> >       hashicorp:
> >         address: https://vault.internal:8200
> > ```
>
> #### HashiCorp fields
>
> | Field | Required | Description |
> | - | - | - |
> | address | No | Vault server URL. Reads VAULT_ADDR env var if unset. |
> | token | No | Vault token. |
> | namespace | No | Vault namespace (HCP Vault / Vault Enterprise). |
> | mountPath | No | KV v2 mount path. Defaults to secret. |
> | roleId | No | AppRole role ID. Must be set together with secretId. |
> | secretId | No | AppRole secret ID. Must be set together with roleId. |
> | kubernetesRole | No | Vault role for Kubernetes auth. Setting it enables login with the pod's service account token. |
> | kubernetesMountPath | No | Mount path of the Kubernetes auth method, without the auth/ prefix. Defaults to kubernetes. |
> | kubernetesTokenPath | No | Path to the service account token file. Defaults to /var/run/secrets/kubernetes.io/serviceaccount/token. |
