---
title: "OAuth 2.0 Authentication: Status"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication: Status."
relates_to: ["bifrost-mcp-auth-oauth", "bifrost-mcp-auth-oauth-3", "bifrost-mcp-auth-oauth-5"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication: Status.

## Status

```bash theme={null}
curl http://localhost:8080/api/oauth/config/oauth_cfg_abc123/status
```

```json theme={null}
{
  "id": "oauth_cfg_abc123",
  "status": "authorized",
  "created_at": "2026-05-20T10:00:00Z",
  "expires_at": "2026-05-27T10:00:00Z",
  "token_id": "oauth_token_xyz",
  "token_expires_at": "2026-05-22T10:00:00Z",
  "token_scopes": ["mcp:read", "mcp:write"]
}
```

Status values:

* `pending` — admin hasn't authorized yet
* `authorized` — token is valid and active
* `failed` — authorization failed or token is invalid
* `revoked` — the token was revoked (via DELETE); the config row is retained with no live token

When a stored token permanently dies later (refresh rejected, provider-side revocation), the status flips on the **token row**, not on the OAuth config: the token moves to `needs_reauth` and the MCP client's connection state shows [`needs_reauth`](#reauthorization). The OAuth config itself stays `authorized`.

## Automatic refresh

Bifrost refreshes access tokens automatically using the stored refresh token, in two layers:

* **In the background** — a worker periodically refreshes tokens that are about to expire, so active clients always have a valid token ready.
* **On use** — if a token is already expired when a request needs it, Bifrost refreshes it inline before forwarding the request.

Background refresh only runs while the MCP client is enabled. Disabling a client pauses it; on re-enable, the token is refreshed on first use. If a client stays disabled long enough for the provider to expire the idle refresh token, [reauthorization](#reauthorization) is required.

Transient refresh failures (network blips, provider hiccups) keep retrying silently. Only a permanent rejection (the provider refuses the refresh token outright) flips the token to `needs_reauth`.

A successful background refresh doesn't just update the stored token: for shared clients it immediately recycles the live connection so it starts using the fresh credential. The recycle is [make-before-break](../gateway#reconnection-behavior) for HTTP and SSE clients, so the connection keeps serving tool calls throughout, and token expiry normally passes with zero failed calls. In a multi-node deployment, only the node that performed the refresh recycles its own connection; the other nodes' connections heal on their next auth failure via the retry described in [Auth failure recovery](../tool-execution#auth-failure-recovery).

## Automatic refresh (cont. 1)

<Warning>
  **Some providers only issue a refresh token when you explicitly ask for one.** Google is the canonical case: without `access_type=offline&prompt=consent` on the authorize URL, the grant contains only an access token, and the client lands in `needs_reauth` at every token expiry (roughly hourly for Google). Bifrost preserves any query parameters already present on the configured `authorize_url`, so append the provider's offline-access parameters there, e.g. `"authorize_url": "https://accounts.google.com/o/oauth2/v2/auth?access_type=offline&prompt=consent"`.
</Warning>
