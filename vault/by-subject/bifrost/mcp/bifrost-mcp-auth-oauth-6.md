---
title: "OAuth 2.0 Authentication: Reauthorization (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication: Reauthorization (cont. 1)."
relates_to: ["bifrost-mcp-auth-oauth", "bifrost-mcp-auth-oauth-5", "bifrost-mcp-auth-oauth-7"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication: Reauthorization (cont. 1).

## Reauthorization (cont. 1)

Error cases: 400 if the client's `auth_type` is not OAuth-based, or if it never completed initial authorization (use `initiate-verification` instead); 404 for an unknown ID; 503 when no OAuth provider is configured. For `per_user_oauth` clients the endpoint repairs the retained admin discovery credential instead, and is gated accordingly; see [Per-User OAuth](./per-user-oauth#admin-discovery-credential).

## Revoke

```bash theme={null}
curl -X DELETE http://localhost:8080/api/oauth/config/oauth_cfg_abc123
```

This deletes the stored token from Bifrost and marks the OAuth configuration `revoked` (the config row is kept, not deleted). Bifrost does **not** call the upstream provider's revocation endpoint — revoke at the provider's dashboard if you need the upstream token invalidated there.

***

## Provider snippets

### GitHub

<Tabs>
  <Tab title="Configuration">
    ```json theme={null}
    {
      "oauth_config": {
        "client_id":     "your-github-app-id",
        "client_secret": "your-github-app-secret",
        "authorize_url": "https://github.com/login/oauth/authorize",
        "token_url":     "https://github.com/login/oauth/access_token",
        "scopes":        ["repo", "user"]
      }
    }
    ```
  </Tab>

  <Tab title="Provider setup">
    1. GitHub → **Settings → Developer settings → OAuth Apps → New OAuth App**
    2. **Homepage URL**: `https://your-bifrost-domain.com`
    3. **Authorization callback URL**: `https://your-bifrost-domain.com/api/oauth/callback`
    4. Copy **Client ID** and generate a **Client Secret**
    5. Paste into the Bifrost config above
  </Tab>
</Tabs>

### Google

<Tabs>
  <Tab title="Configuration">
    ```json theme={null}
    {
      "oauth_config": {
        "client_id":     "your-google-client-id.apps.googleusercontent.com",
        "client_secret": "your-google-client-secret",
        "authorize_url": "https://accounts.google.com/o/oauth2/v2/auth",
        "token_url":     "https://oauth2.googleapis.com/token",
        "scopes":        ["openid", "email", "profile"]
      }
    }
    ```
  </Tab>

  <Tab title="Provider setup">
    1. [Google Cloud Console](https://console.cloud.google.com) → create a project
    2. Configure the OAuth consent screen
    3. Create an **OAuth 2.0 Client ID** (Web application)
    4. Add `https://your-bifrost-domain.com/api/oauth/callback` to **Authorized redirect URIs**
    5. Copy Client ID + Client Secret into the Bifrost config above
  </Tab>
</Tabs>

***

## Public URL configuration

The `redirect_uri` Bifrost registers and the consent URLs it builds are derived from the request `Host` header by default. Behind a reverse proxy, override them with:

* `mcp_external_client_url` — public base URL Bifrost uses both for the consent pages it surfaces and as the `redirect_uri` registered with upstream providers

See [Reverse Proxy configuration →](../../deployment-guides/config-json/client#reverse-proxy) for the full reference.

<Warning>
  **Changing `mcp_external_client_url` after an upstream provider has been registered breaks already-authorized clients.** Upstream providers lock the `redirect_uri` to whatever was registered during DCR. To recover, delete and recreate the affected client so Bifrost re-registers with the new URL (reauthorization alone reuses the registered client and cannot fix the mismatch). For manually registered credentials, add the new redirect URI at the provider's dashboard, then [reauthorize](#reauthorization).
</Warning>

***
