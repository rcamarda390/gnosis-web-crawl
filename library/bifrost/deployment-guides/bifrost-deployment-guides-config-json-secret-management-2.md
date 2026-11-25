---
title: "Secret Management: Configuration (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management-3.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Configuration (cont. 2).

## Configuration (cont. 2)

> [tab] GCP Secret Manager
>
> > [tab] Workload Identity (recommended)
> >
> > Bind a GCP service account to your GKE pod or Compute Engine instance and omit credentials - Application Default Credentials are used automatically.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "gcp-secret-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "gcp": {
> >         "project_id": "my-gcp-project"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Service account key
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "gcp-secret-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "gcp": {
> >         "project_id": "my-gcp-project",
> >         "credentials_json": "env.GCP_CREDENTIALS_JSON"
> >       }
> >     }
> >   }
> > }
> > ```
> >
> > credentials_json accepts a JSON string (the full key file contents) or a file path on disk.
>
> #### GCP fields
>
> | Field | Required | Description |
> | - | - | - |
> | project_id | Yes | GCP project containing your secrets. |
> | credentials_json | No | Service account key JSON string or file path. If omitted, Application Default Credentials are used. |
>
> Required IAM role: roles/secretmanager.secretAccessor for read_only. For read_and_write, also grant roles/secretmanager.secretCreator, roles/secretmanager.secretVersionAdder, and roles/secretmanager.secretDeleter.

## Configuration (cont. 3)

> [tab] HashiCorp Vault
>
> Bifrost uses the KV v2 secrets engine. Auth is resolved in order: explicit token → AppRole → Kubernetes auth → ambient VAULT_TOKEN env var.
>
> > [tab] Token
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
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "hashicorp-vault",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "hashicorp": {
> >         "address": "https://vault.internal:8200",
> >         "mount_path": "secret",
> >         "role_id": "env.VAULT_ROLE_ID",
> >         "secret_id": "env.VAULT_SECRET_ID"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Kubernetes
> >
> > Log in with the pod's service account token through Vault's Kubernetes auth method. kubernetes_role is the Vault role bound to Bifrost's service account and namespace.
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
> >         "address": "https://vault.internal:8200",
> >         "kubernetes_role": "bifrost",
> >         "kubernetes_mount_path": "kubernetes"
> >       }
> >     }
> >   }
> > }
> > ```
> >
> > See [Secret Management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) for the Vault-side role setup.
>
> > [tab] Ambient token
> >
