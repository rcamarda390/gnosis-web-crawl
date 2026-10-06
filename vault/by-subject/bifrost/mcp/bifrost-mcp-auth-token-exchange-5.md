---
title: "Token Exchange (On-Behalf-Of): Setup (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Token Exchange (On-Behalf-Of): Setup (cont. 1)."
relates_to: ["bifrost-mcp-auth-token-exchange", "bifrost-mcp-auth-token-exchange-4", "bifrost-mcp-auth-token-exchange-6"]
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Token Exchange (On-Behalf-Of): Setup (cont. 1).

## Setup (cont. 1)

       * **Scopes** (optional, comma-separated) — include `offline_access` where your identity provider supports it, so exchanges issue refresh tokens and the retained admin discovery credential stays self-renewing. For Microsoft Entra ID specifically: `offline_access` is the *only* additional scope that combines with the audience's default resource access — leave it as the sole entry to keep both; any other scope here replaces the default resource scope entirely rather than adding to it, and Entra rejects a `.default` + custom-scope combination outright — if you need narrower, specific permissions instead of the audience's default access, list only named resource scopes here (e.g. `api://jira-mcp/access_as_user`), with no `.default` entry at all
    6. Click **Create** — Bifrost exchanges *your own* signed-in identity token, verifies the upstream connection, and discovers tools
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "jira",
            "connection_type": "http",
            "connection_string": "https://jira-mcp.internal/mcp",
            "auth_type": "token_exchange",
            "token_exchange": {
              "audience": "api://jira-mcp",
              "client_id": "env.JIRA_EXCHANGE_CLIENT_ID",
              "client_secret": "env.JIRA_EXCHANGE_CLIENT_SECRET",
              "scopes": ["jira.read", "jira.write", "offline_access"]
            },
            "tools_to_execute": ["*"]
          }
        ]
      }
    }
    ```

    `audience` is always required. `client_id` is required unless `use_idp_credentials` is `true`, in which case `client_id`/`client_secret` are ignored and the exchange runs as your SSO login application instead — required for Microsoft Entra ID:

    ```json theme={null}
    "token_exchange": {
      "audience": "<entra-resource-app-client-id>",
      "use_idp_credentials": true
    }
    ```

## Setup (cont. 2)

    `client_id` and `client_secret` support `env.VAR_NAME` and `vault.path` references — plain values also work (encrypted at rest, redacted in API responses).

    At boot the client lands in **`pending_verification`** state. From the MCP Gateway UI, open the client and click **Verify as me** — see [Verification](#verification) below.

    <Note>
      `token_exchange` cannot be combined with a `dual_credential_conflict_behavior` of `error`: token exchange relies on requests that may carry both an identity token and a virtual key, and `error` would reject exactly those requests. Creating a `token_exchange` client while the behavior is `error` (or switching the behavior to `error` while one exists) is rejected — see [Dual-credential behavior](../gateway-auth#identity-modes-at-consent) for the setting.
    </Note>
  </Tab>
</Tabs>

***
