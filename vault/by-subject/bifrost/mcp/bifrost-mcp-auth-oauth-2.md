---
title: "OAuth 2.0 Authentication: Configuration (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication: Configuration (cont. 1)."
relates_to: ["bifrost-mcp-auth-oauth", "bifrost-mcp-auth-oauth-3"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication: Configuration (cont. 1).

## Configuration (cont. 1)

    ```json theme={null}
    {
      "status": "pending_oauth",
      "message": "OAuth authorization required",
      "oauth_config_id": "oauth_cfg_abc123",
      "authorize_url": "https://auth.example.com/oauth/authorize?client_id=…&state=…",
      "expires_at": "2026-05-30T12:30:00Z",
      "mcp_client_id": "mcp_client_abc123",
      "complete_url": "/api/mcp/client/oauth_cfg_abc123/complete-oauth",
      "status_url": "/api/oauth/config/oauth_cfg_abc123/status",
      "next_steps": [
        "1. Open authorize_url in a browser to approve access",
        "2. Poll status_url to check when status becomes 'authorized'",
        "3. POST complete_url to activate the MCP client"
      ]
    }
    ```

    Redirect the admin to `authorize_url`. After they authorize, the upstream redirects to `/api/oauth/callback`, Bifrost exchanges the code for tokens, and you finalize the client by POSTing `complete_url`:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client/oauth_cfg_abc123/complete-oauth
    ```

    <Note>
      The path parameter of `complete-oauth` is the **`oauth_config_id`** from the response above — not the MCP client ID. Poll `status_url` until it reports `"authorized"` before calling it.
    </Note>
  </Tab>

  <Tab title="config.json">
    Declare the client with an inline `oauth_config` block:

    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "authenticated-service",
            "connection_type": "http",
            "connection_string": "https://api.example.com/mcp",
            "auth_type": "oauth",
            "oauth_config": {
              "client_id": "your-client-id",
              "client_secret": "your-client-secret",
              "scopes": ["mcp:read"]
            },
            "tools_to_execute": ["*"]
          }
        ]
      }
    }
    ```

## Configuration (cont. 2)

    The `oauth_config` block itself is optional, and every inner field is optional. `authorize_url` / `token_url` come from RFC 8414 discovery off `connection_string` when the upstream supports it, and `client_id` / `client_secret` can be obtained via RFC 7591 Dynamic Client Registration. The minimum viable declaration is `{ "auth_type": "oauth", "connection_string": "..." }`.

    <Note>
      `client_id` and `client_secret` support `env.VAR_NAME` and `vault.path` references — `"client_secret": "env.GITHUB_SECRET"` resolves from the environment at runtime, and the reference (not the resolved secret) is what gets stored. Plain values also work (encrypted at rest, redacted in API responses). The other fields (`authorize_url`, `token_url`, `registration_url`, `scopes`) take literal values only.
    </Note>

    At boot the client lands in **`pending_verification`** state because the OAuth flow still needs a live admin browser session to complete. From the MCP Gateway UI, open the client and click **Authorize** — the same browser popup the Web UI Create flow uses. On success the OAuth tokens are stored, the tool list is discovered, and the client transitions to `healthy`.

    The same flow is scriptable: `POST /api/mcp/client/{id}/initiate-verification` (this time `{id}` *is* the MCP client ID) returns the same `authorize_url` / `status_url` / `complete_url` payload as the create flow above — open `authorize_url` in a browser, poll `status_url`, then POST `complete_url`. Safe to call again if a previous attempt expired or was abandoned.

    Once authorized, the OAuth credentials live in the encrypted `oauth_configs` table and the `pending_oauth_config_json` stash is cleared from the row; see [Token management](#token-management).
