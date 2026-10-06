---
title: "OAuth 2.0 Authentication: Configuration (cont. 3)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication: Configuration (cont. 3)."
relates_to: ["bifrost-mcp-auth-oauth", "bifrost-mcp-auth-oauth-2", "bifrost-mcp-auth-oauth-4"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication: Configuration (cont. 3).

## Configuration (cont. 3)

    **Lifecycle across restarts and config edits:** the authorized state is server-side and survives restarts and config.json re-syncs. Mutable fields (tool lists, headers, pricing, etc.) can be edited freely in config.json. Immutable fields (`auth_type`, `connection_type`, `connection_string`, `stdio_config`) cannot be changed after creation: file edits to them are **ignored**, matching the update API (which does not accept them), and Bifrost logs a warning naming the ignored fields at the next boot. To change any of them, delete the client, update the file entry, and restart. The `oauth_config` block is different: editing it on an already-authorized client **rotates** the stored OAuth credentials in place (see [Rotation](#rotation)), with a boot warning that existing sessions must re-authenticate. Only fields present in the file participate; absent fields keep their stored values.
  </Tab>
</Tabs>

By default this connection is per-call (a fresh connection and credential resolution per tool call, no shared upstream connection to keep alive) — see [Session Stickiness](../connecting-to-servers#session-stickiness-http-only) to make it sticky instead.

***

## PKCE for public clients

For applications without a client secret, omit `client_secret` and Bifrost will automatically generate PKCE code verifiers:

```json theme={null}
{
  "oauth_config": {
    "client_id": "your-public-client-id",
    "authorize_url": "https://auth.example.com/oauth/authorize",
    "token_url": "https://auth.example.com/oauth/token",
    "scopes": ["mcp:read"]
  }
}
```

***

## Dynamic Client Registration (RFC 7591)

If your OAuth provider supports DCR, omit `client_id` and `client_secret` and provide a `registration_url` (or just a `server_url` for discovery):

```json theme={null}
{
  "oauth_config": {
    "registration_url": "https://auth.example.com/oauth/register",
    "server_url":       "https://api.example.com",
    "resource":         "https://api.example.com",
    "scopes": ["mcp:read", "mcp:write"]
  }
}
```

Bifrost will:

1. Discover OAuth endpoints from `server_url` (if needed)
2. Send the OAuth `resource` indicator during authorization and token exchange only when `resource` is provided.
3. Register a new client via `registration_url`
4. Continue with the standard authorize / token exchange flow

<Warning>
  The `redirect_uri` Bifrost registers with the upstream provider is locked to Bifrost's current public URL (`mcp_external_client_url`, or the request `Host` header if unset). If you change Bifrost's public URL later, the upstream provider will reject the next authorize call with **"Invalid redirect URI"**. Reauthorization reuses the registered client, so it cannot fix the mismatch on its own: delete the client and recreate it so Bifrost re-runs DCR against the new URL. (For manually registered credentials, add the new redirect URI in the provider's dashboard instead, then [reauthorize](#reauthorization).)
</Warning>

***

## OAuth discovery

If only `client_id` and `server_url` are provided, Bifrost will probe in order:

1. `<server_url>/.well-known/oauth-authorization-server` (RFC 8414)
2. `<server_url>/.well-known/openid-configuration`
3. MCP server metadata returned by the server itself

```json theme={null}
{
  "oauth_config": {
    "client_id":  "your-client-id",
    "server_url": "https://api.example.com",
    "scopes":     ["mcp:read"]
  }
}
```

***
