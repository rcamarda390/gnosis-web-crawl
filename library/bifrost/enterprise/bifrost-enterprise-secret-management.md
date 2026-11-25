---
title: "Secret Management"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-2.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management.

> Connect AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, or Azure Key Vault so Bifrost never stores plaintext API keys in its database.

## Overview

By default, Bifrost stores provider API keys, virtual key values, and other credentials in its config database. Secret Management lets you keep those values in your own secret manager - Bifrost stores a reference and resolves the real value at runtime.

Once connected, any secret field in Bifrost (provider keys, virtual key values, MCP auth headers, etc.) accepts a vault.<path> reference alongside the existing env.<VAR> and plaintext options.

> [!NOTE]
>
> Secret Management is an Enterprise-only feature and requires a PostgreSQL config store.

## Access modes

Set access_mode to control how much Bifrost interacts with your vault:

| Mode | What Bifrost does |
| - | - |
| read_only (default) | Resolves vault.<path> references. Never writes to or deletes from the backend. |
| read_and_write | Also auto-stores plaintext values you save via the dashboard or API, and deletes owned secrets when you remove an entity. |

Start with read_only if you want to manage secrets yourself. Use read_and_write if you want Bifrost to handle it - useful when migrating existing plaintext keys, since Bifrost pushes the value to the vault on the next save.

## Setup

Pick your backend and add a vault_store block inside your existing config_store in config.json. Credential fields in this block accept a plain value or an env.<VAR> reference, but not a vault.<path> reference, since they are read before the vault is connected.

## Setup (cont. 1)

> [tab] AWS Secrets Manager
>
> > [tab] IAM role (recommended)
> >
> > Attach an IAM role to your EC2 instance, ECS task, or EKS pod. No credentials needed in config - the SDK inherits the role automatically. For EKS with IRSA, annotate your service account with the role ARN and leave credentials unset.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "aws-secrets-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "aws": {
> >         "region": "us-east-1"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Static credentials
> >
> > Use static credentials when IAM roles are not available. access_key_id and secret_access_key must always be set together.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "aws-secrets-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "aws": {
> >         "region": "us-east-1",
> >         "access_key_id": "env.AWS_ACCESS_KEY_ID",
> >         "secret_access_key": "env.AWS_SECRET_ACCESS_KEY"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Role assumption
> >
> > Assume a cross-account or restricted IAM role on top of any existing credential source (instance profile, static credentials, or IRSA).
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "aws-secrets-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "aws": {
> >         "region": "us-east-1",
> >         "role_arn": "arn:aws:iam::123456789012:role/BifrostSecretsReader"
> >       }
> >     }
> >   }
> > }
> > ```
>
> #### AWS fields
>
> | Field | Required | Description |
> | - | - | - |
