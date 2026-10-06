---
title: "OAuth 2.0 Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication."
relates_to: ["bifrost-mcp-auth-oauth-2"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication.

> Admin-side OAuth 2.0 for MCP servers. Single shared token, automatic refresh, PKCE, dynamic client registration.

## Overview

`auth_type: "oauth"` covers **server-level OAuth**: the admin authenticates once during MCP client setup, Bifrost stores the resulting token, and every subsequent request to that MCP server uses the same token regardless of which caller hit Bifrost.

If you need each end-user to authenticate themselves (personal Notion workspace, personal GitHub repos, etc.), use [Per-User OAuth](./per-user-oauth) instead.

This auth type is only valid for **HTTP** and **SSE** connections.

What Bifrost handles for you:

* **Automatic token refresh** before expiration
* **PKCE** for public clients (no client secret)
* **Dynamic Client Registration** (RFC 7591)
* **OAuth discovery** from server URLs (`.well-known/oauth-authorization-server`, `.well-known/openid-configuration`)
* **Secure token storage** (encrypted at rest)

***

## OAuth flow

Bifrost implements the **Authorization Code** flow:

```mermaid theme={null}
sequenceDiagram
    participant User as "Admin"
    participant Bifrost
    participant AuthServer as "OAuth Provider"
    participant MCPServer as "MCP Server"

    User->>Bifrost: Create MCP client (auth_type=oauth)
    Bifrost-->>User: authorize_url
    User->>AuthServer: Sign in and authorize
    AuthServer-->>Bifrost: /api/oauth/callback?code=…&state=…
    Bifrost->>AuthServer: Exchange code for token
    AuthServer-->>Bifrost: access_token + refresh_token
    Bifrost->>Bifrost: Encrypt and store
    Bifrost->>MCPServer: Connect with Authorization: Bearer …
    Bifrost-->>User: MCP client connected
```

***

## Configuration

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **MCP Gateway** and click **New MCP Server**
    2. Pick **HTTP** or **SSE** as the connection type, fill in the **Connection URL**
    3. Set **Auth Type** to **OAuth 2.0**
    4. Fill in the OAuth fields:
       * **Client ID** (optional — leave blank for Dynamic Client Registration)
       * **Client Secret** (optional — omit for PKCE public clients)
       * **Authorize URL** (optional — leave blank to use OAuth discovery)
       * **Token URL** (optional — same)
       * **Scopes** (comma-separated)
    5. Click **Create** — Bifrost runs the OAuth dance in a popup
    6. Sign in and authorize on the upstream provider
    7. The popup closes and the MCP client is persisted with the token

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-auth-oauth-popup.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=0125772b0c96a8f04ac5e4c80f73e385" alt="OAuth flow popup opened from the MCP client creation step, landing on the upstream provider's consent screen" width="3492" height="2366" data-path="media/ui-mcp-auth-oauth-popup.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -d '{
        "name": "authenticated-service",
        "connection_type": "http",
        "connection_string": "https://api.example.com/mcp",
        "auth_type": "oauth",
        "oauth_config": {
          "client_id": "your-client-id",
          "client_secret": "your-client-secret",
          "authorize_url": "https://auth.example.com/oauth/authorize",
          "token_url": "https://auth.example.com/oauth/token",
          "scopes": ["mcp:read", "mcp:write"]
        },
        "tools_to_execute": ["*"]
      }'
    ```

    Response:
