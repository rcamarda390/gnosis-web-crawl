---
title: "Secret Management: Configuration (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management: Configuration (cont. 3)."
relates_to: ["bifrost-deployment-guides-config-json-secret-management", "bifrost-deployment-guides-config-json-secret-management-2", "bifrost-deployment-guides-config-json-secret-management-4"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management: Configuration (cont. 3).

## Configuration (cont. 3)

    <Tabs group="cj-hcp-auth">
      <Tab title="Token">
        ```json theme={null}
        {
          "config_store": {
            "vault_store": {
              "enabled": true,
              "type": "hashicorp-vault",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "hashicorp": {
                "address": "https://vault.internal:8200",
                "token": "env.VAULT_TOKEN"
              }
            }
          }
        }
        ```
      </Tab>

      <Tab title="AppRole">
        ```json theme={null}
        {
          "config_store": {
            "vault_store": {
              "enabled": true,
              "type": "hashicorp-vault",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "hashicorp": {
                "address": "https://vault.internal:8200",
                "mount_path": "secret",
                "role_id": "env.VAULT_ROLE_ID",
                "secret_id": "env.VAULT_SECRET_ID"
              }
            }
          }
        }
        ```
      </Tab>

      <Tab title="Ambient token">
        If `VAULT_TOKEN` is set in the environment and no `token` or AppRole is configured, Bifrost inherits it automatically. Useful with Vault Agent injection.

        ```json theme={null}
        {
          "config_store": {
            "vault_store": {
              "enabled": true,
              "type": "hashicorp-vault",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "hashicorp": {
                "address": "https://vault.internal:8200"
              }
            }
          }
        }
        ```
      </Tab>
    </Tabs>

    #### HashiCorp fields

## Configuration (cont. 4)

    | Field | Required | Description |
    | - | - | - |
    | `address` | No | Vault server URL. Reads `VAULT_ADDR` env var if unset. |
    | `token` | No | Vault token. |
    | `namespace` | No | Vault namespace (HCP Vault / Vault Enterprise). |
    | `mount_path` | No | KV v2 mount path. Defaults to `secret`. |
    | `role_id` | No | AppRole role ID. Must be set together with `secret_id`. |
    | `secret_id` | No | AppRole secret ID. Must be set together with `role_id`. |

    **Minimum Vault policy** for `read_only`:

    ```hcl theme={null}
    path "secret/data/bifrost/*" {
      capabilities = ["read"]
    }
    path "secret/metadata/bifrost/*" {
      capabilities = ["list"]
    }
    ```

    Add `create`, `update`, and `delete` on both paths for `read_and_write`.
  </Tab>
</Tabs>

***

## Common fields

These apply regardless of backend:

| Field | Required | Description |
| - | - | - |
| `enabled` | Yes | Enable vault integration. |
| `type` | Yes | Backend: `aws-secrets-manager`, `gcp-secret-manager`, or `hashicorp-vault`. |
| `prefix` | No | Path prefix for Bifrost-managed secrets. Defaults to `bifrost`. |
| `access_mode` | No | `read_only` (default) - resolve refs only. `read_and_write` - also auto-store plaintext values and delete owned secrets on removal. |

***

## Using vault references

Once configured, any secret field accepts a `vault.<path>` reference:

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

***
