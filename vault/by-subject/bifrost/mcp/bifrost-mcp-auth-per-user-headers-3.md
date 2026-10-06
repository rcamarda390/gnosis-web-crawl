---
title: "Per-User Headers: Setup (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User Headers: Setup (cont. 1)."
relates_to: ["bifrost-mcp-auth-per-user-headers", "bifrost-mcp-auth-per-user-headers-2", "bifrost-mcp-auth-per-user-headers-4"]
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User Headers: Setup (cont. 1).

## Setup (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -d '{
        "name": "acme_api",
        "connection_type": "http",
        "connection_string": "https://api.acme.example.com/mcp",
        "auth_type": "per_user_headers",
        "per_user_header_keys": ["X-API-Key", "X-Tenant-ID"],
        "user_headers": {
          "X-API-Key":   "your-admin-sample-key",
          "X-Tenant-ID": "your-admin-sample-tenant"
        },
        "headers": {
          "X-Region": { "value": "us-east-1" }
        },
        "tools_to_execute": ["*"]
      }'
    ```

    | Field | Type | Purpose |
    | - | - | - |
    | `per_user_header_keys` | `string[]` | Required header names end-users must supply. The schema. |
    | `user_headers` | `map[string]string` | Admin's sample values for the one-time verify. Discarded after the create call; only the [`verify-headers` flow](#admin-discovery-credential) retains them as the admin discovery credential. |
    | `headers` | `map[string]EnvVar` | Optional static admin headers that accompany every per-user request. |

    On success, Bifrost runs the upstream verify with `user_headers`, attaches the discovered tools, persists the MCP client, and returns:

    ```json theme={null}
    {
      "status": "success",
      "message": "MCP client registered. 12 tools discovered. Each user will submit their own headers on first tool use."
    }
    ```

    If the verify fails, the call returns `422 Unprocessable Entity` with the upstream error — nothing is persisted.
  </Tab>

  <Tab title="config.json">
    Declare the client with `auth_type: "per_user_headers"` and the required header-name schema. The admin's sample values aren't included in config.json — they're collected by the UI when verification runs.

## Setup (cont. 2)

    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "acme_api",
            "connection_type": "http",
            "connection_string": "https://api.acme.example.com/mcp",
            "auth_type": "per_user_headers",
            "per_user_header_keys": ["X-API-Key", "X-Tenant-ID"],
            "headers": {
              "X-Region": "us-east-1"
            },
            "tools_to_execute": ["*"]
          }
        ]
      }
    }
    ```

    At boot the client lands in **`pending_verification`** state. From the MCP Gateway UI, open the client and click **Verify** — Bifrost opens the same sample-values dialog the Web UI Create flow uses. Submit values, the upstream verify runs, tools are discovered, the values are retained as the [admin discovery credential](#admin-discovery-credential) for later tool-list refresh, and the client transitions to `healthy`.

    The same step is scriptable — no browser involved:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client/{id}/verify-headers \
      -H "Content-Type: application/json" \
      -d '{
        "user_headers": {
          "X-API-Key": "sample-admin-key",
          "X-Tenant-ID": "verification-tenant"
        }
      }'
    ```

    `user_headers` must cover every declared key. On success the response carries `tools_count` and the client transitions to `healthy`; a `422` means the upstream verify failed (retry with different values). A `409` means the client was already verified and its [admin discovery credential](#admin-discovery-credential) is healthy (or absent), so there is nothing to re-verify. The one legitimate repeat call is a repair: while the admin credential sits in `needs_update`, the endpoint accepts fresh sample values and flips the credential back to `active` on success.
