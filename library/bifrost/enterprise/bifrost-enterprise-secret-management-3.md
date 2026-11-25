---
title: "Secret Management: Setup (cont. 4)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Setup (cont. 4)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-4.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Setup (cont. 4).

## Setup (cont. 4)

> [tab] HashiCorp Vault
>
> Bifrost uses the KV v2 secrets engine. Auth is resolved in order: explicit token → AppRole → Kubernetes auth → ambient VAULT_TOKEN env var. Tokens issued by an AppRole or Kubernetes login are renewed in the background, and Bifrost logs in again once a token reaches its max TTL.
>
> > [tab] Token
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "hashicorp-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "hashicorp": {
> >         "address": "https://vault.internal:8200",
> >         "token": "env.VAULT_TOKEN"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] AppRole
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "hashicorp-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "hashicorp": {
> >         "address": "https://vault.internal:8200",
> >         "role_id": "env.VAULT_ROLE_ID",
> >         "secret_id": "env.VAULT_SECRET_ID",
> >         "mount_path": "secret"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Kubernetes
> >
> > When Bifrost runs on Kubernetes, it can log in with its pod's service account token through Vault's [Kubernetes auth method](https://developer.hashicorp.com/vault/docs/auth/kubernetes). No Vault token or AppRole secret has to be distributed to the pod.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "hashicorp-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "hashicorp": {
> >         "address": "https://vault.internal:8200",
> >         "kubernetes_role": "bifrost"
> >       }
> >     }
> >   }
> > }
> > ```
> >

## Setup (cont. 5)

> > Bifrost reads the service account token from /var/run/secrets/kubernetes.io/serviceaccount/token and calls auth/kubernetes/login. The token file is read again on every login, so rotated projected tokens are picked up. Set kubernetes_mount_path if the auth method is enabled at a path other than kubernetes, and kubernetes_token_path if the token is mounted somewhere else.
> >
> > Vault-side setup. Enable the auth method, then bind a role to the service account and namespace Bifrost runs as:
> >
> > ```bash theme={null}
> > vault auth enable kubernetes
> >
> > # When Vault runs inside the same cluster. For an external Vault, also pass
> > # token_reviewer_jwt and kubernetes_ca_cert (see the Vault Kubernetes auth docs).
> > vault write auth/kubernetes/config \
> >   kubernetes_host="https://kubernetes.default.svc"
> >
> > vault write auth/kubernetes/role/bifrost \
> >   bound_service_account_names=bifrost \
> >   bound_service_account_namespaces=bifrost \
> >   token_policies=bifrost-read \
> >   token_ttl=1h
> > ```
> >
> > bifrost-read is the policy shown under Minimum Vault policy below. The role name you create here is the value of kubernetes_role.
> >
> > > [!NOTE]
> > >
> > > The pod must mount its service account token. Kubernetes does this by default; if your pod spec sets automountServiceAccountToken: false, mount a projected token and point kubernetes_token_path at it.
>
> > [tab] Ambient token
> >
> > If VAULT_TOKEN is set in the environment and no token, AppRole, or Kubernetes role is configured, Bifrost inherits it automatically. Useful with Vault Agent injection.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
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
