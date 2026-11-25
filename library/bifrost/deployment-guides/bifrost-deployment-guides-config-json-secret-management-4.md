---
title: "Secret Management: Configuration (cont. 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Configuration (cont. 6)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management-3.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Configuration (cont. 6).

## Configuration (cont. 6)

> Required role: Key Vault Secrets User for read_only, Key Vault Secrets Officer for read_and_write. With access policies, grant Get and List, plus Set, Delete, and Recover for read_and_write.
>
> Key Vault secret names allow only letters, digits, and -. Reference your own secrets by their exact name (vault.openai-api-key). A path containing /, _, or . is encoded to a different name, as described in [Azure Key Vault secret names](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md).

## Common fields

These apply regardless of backend:

| Field | Required | Description |
| - | - | - |
| enabled | Yes | Enable vault integration. |
| type | Yes | Backend: aws-secrets-manager, gcp-secret-manager, hashicorp-vault, or azure-key-vault. |
| prefix | No | Path prefix for Bifrost-managed secrets. Defaults to bifrost. |
| access_mode | No | read_only (default) - resolve refs only. read_and_write - also auto-store plaintext values and delete owned secrets on removal. |

Credential fields inside vault_store (for example token, kubernetes_role, vault_url, client_secret) accept a plain value or an env.<VAR> reference. A vault.<path> reference does not work here, because these fields are read before the vault is connected.

## Using vault references

Once configured, any secret field accepts a vault.<path> reference:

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

## Full example

```json theme={null}
{
  "config_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_HOST",
      "port": "5432",
      "user": "env.PG_USER",
      "password": "env.PG_PASSWORD",
      "db_name": "bifrost",
      "ssl_mode": "require"
    },
    "vault_store": {
      "enabled": true,
      "type": "aws-secrets-manager",
      "prefix": "bifrost",
      "access_mode": "read_and_write",
      "aws": {
        "region": "us-east-1"
      }
    }
  },
  "providers": {
    "openai": {
      "keys": [
        {
          "models": ["gpt-4o", "gpt-4o-mini"],
          "value": "vault.bifrost/providers/openai/key"
        }
      ]
    },
    "anthropic": {
      "keys": [
        {
          "models": ["claude-opus-4-8", "claude-sonnet-4-6"],
          "value": "vault.bifrost/providers/anthropic/key"
        }
      ]
    }
  }
}
```
