---
title: "OAuth 2.0 Authentication: Configuration (cont. 3)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Configuration (cont. 3)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-4.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Configuration (cont. 3).

## Configuration (cont. 3)

> The same flow is scriptable: POST /api/mcp/client/{id}/initiate-verification (this time {id} *is* the MCP client ID) returns the same authorize_url / status_url / complete_url payload as the create flow above — open authorize_url in a browser, poll status_url, then POST complete_url. Safe to call again if a previous attempt expired or was abandoned.
>
> Once authorized, the OAuth credentials live in the encrypted oauth_configs table and the pending_oauth_config_json stash is cleared from the row; see Token management.
>
> Lifecycle across restarts and config edits: the authorized state is server-side and survives restarts and config.json re-syncs. Mutable fields (tool lists, headers, pricing, etc.) can be edited freely in config.json. Immutable fields (auth_type, connection_type, connection_string, stdio_config) cannot be changed after creation: file edits to them are ignored, matching the update API (which does not accept them), and Bifrost logs a warning naming the ignored fields at the next boot. To change any of them, delete the client, update the file entry, and restart. The oauth_config block is different: editing it on an already-authorized client rotates the stored OAuth credentials in place (see Rotation), with a boot warning that existing sessions must re-authenticate. Only fields present in the file participate; absent fields keep their stored values.

By default this connection is per-call (a fresh connection and credential resolution per tool call, no shared upstream connection to keep alive) — see [Session Stickiness](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) to make it sticky instead.

## PKCE for public clients

For applications without a client secret, omit client_secret and Bifrost will automatically generate PKCE code verifiers:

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

## Client ID Metadata Documents

Bifrost publishes a client metadata document describing itself: its name, the redirect URI it signs in with, and that it is a public client with no secret. An authorization server that supports these documents accepts the document's address as the client ID and reads it during sign-in, so nothing has to be registered beforehand and there is no client secret to manage.

When Client ID is left blank, Bifrost uses its document automatically when all of these hold, and falls back to Dynamic Client Registration otherwise:

* the authorization server advertises support for client metadata documents;
* Bifrost is reachable over public HTTPS (a local or plain-HTTP address cannot be fetched by the authorization server), or you host the document yourself;
* a token URL you entered by hand belongs to that same authorization server. Bifrost does not check a hand-entered authorization URL, so make sure it belongs to the same server too.

Turn on Use Bifrost's client metadata document ("use_client_metadata_document": true in oauth_config) to use the document even when the authorization server does not advertise support, for example when its endpoints cannot be discovered and you enter them by hand:

```json theme={null}
{
  "oauth_config": {
    "authorize_url": "https://auth.example.com/oauth/authorize",
    "token_url": "https://auth.example.com/oauth/token",
    "use_client_metadata_document": true
  }
}
```
