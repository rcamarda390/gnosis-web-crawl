---
title: "Secret Management: Setup (cont. 3)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management: Setup (cont. 3)."
relates_to: ["bifrost-enterprise-secret-management", "bifrost-enterprise-secret-management-2", "bifrost-enterprise-secret-management-4"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management: Setup (cont. 3).

## Setup (cont. 3)

    <Tabs group="hcp-auth">
      <Tab title="Token">
        ```json theme={null}
        {
          "config_store": {
            ...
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
            ...
            "vault_store": {
              "enabled": true,
              "type": "hashicorp-vault",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "hashicorp": {
                "address": "https://vault.internal:8200",
                "role_id": "env.VAULT_ROLE_ID",
                "secret_id": "env.VAULT_SECRET_ID",
                "mount_path": "secret"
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
            ...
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

## Setup (cont. 4)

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

## Using vault references

Any secret field in Bifrost that supports `env.<VAR>` also supports `vault.<path>`. This covers provider keys, virtual key values, MCP auth headers, plugin credentials, observability tokens, and more. Type the reference directly in the dashboard or set it in `config.json`.

<img src="https://mintcdn.com/bifrost/ZIccGHWjkg6tWp4k/media/ui-provider-key-vault-ref.png?fit=max&auto=format&n=ZIccGHWjkg6tWp4k&q=85&s=f291a4788327c5fe46c9b526b703a491" alt="Provider key field showing vault reference badge" width="2916" height="1680" data-path="media/ui-provider-key-vault-ref.png" />

For example, a provider key in `config.json`:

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

### Fragment references

If your secret manager holds a JSON object with multiple keys, use `vault.<path>#<key>` to extract a single field.

For example, if `prod/shared-keys` contains:

```json theme={null}
{
  "openai_api_key": "sk-...",
  "anthropic_api_key": "sk-ant-..."
}
```

You can reference each key independently:

```
vault.prod/shared-keys#openai_api_key
vault.prod/shared-keys#anthropic_api_key
```

Both resolve to their respective values with a single backend fetch for the shared secret.

<Note>
  Fragment references are never auto-deleted by Bifrost in `read_and_write` mode, because the secret is externally managed and may be shared with other services.
</Note>

***
