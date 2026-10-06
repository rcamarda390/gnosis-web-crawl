---
title: "OAuth 2.0 Authentication: Rotation"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication: Rotation."
relates_to: ["bifrost-mcp-auth-oauth", "bifrost-mcp-auth-oauth-4", "bifrost-mcp-auth-oauth-6"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication: Rotation.

## Rotation

`PUT /api/mcp/client/{id}` accepts an `oauth_config` block for clients with `auth_type` `oauth` or `per_user_oauth` (400 for any other auth type). Any field can be rotated: `client_id`, `client_secret`, `authorize_url`, `token_url`, `registration_url`, `resource`, `scopes`. Rotation applies the changed fields **in place** on the same OAuth config row; it does not create a new row and does not re-run discovery or client registration.

```bash theme={null}
curl -X PUT http://localhost:8080/api/mcp/client/mcp_client_abc123 \
  -H "Content-Type: application/json" \
  -d '{
    "oauth_config": {
      "client_id": "new-client-id",
      "client_secret": "new-client-secret"
    }
  }'
```

Semantics:

* **Unset fields preserve stored values.** `client_id` / `client_secret` follow the SecretVar masked-placeholder convention (sending back the redacted value from a GET means "keep"); the other fields treat empty as "not provided".
* **Any actual change cascades.** Every token bound to that OAuth config flips to `needs_reauth`, regardless of auth mode: the shared connection token, every per-user token, and the retained admin discovery credential alike. Shared clients surface it on the next reconnect; per-user callers get the standard reauth URL on their next tool call.
* **A no-op round-trip is safe.** Re-sending the stored values does not cascade anything.
* **Cannot run while the client is (or is being) disabled** (400; enable the client first, or send the enable and rotation as separate requests).

The same rotation applies to config.json-declared clients: editing the `oauth_config` block of an already-authorized client rotates the stored config at the next boot and cascades `needs_reauth`, with a boot warning that existing sessions must re-authenticate.

## Rotation (cont. 1)

<Warning>
  Rotating `client_id` or `client_secret` immediately signs out every current session on the MCP client, shared and per-user alike. Everyone re-authenticates against the new credentials; for the shared connection itself, that means clicking **Reauthorize** (below).
</Warning>

## Reauthorization

A shared OAuth client whose credential permanently dies lands in the **`needs_reauth`** connection state: the client was authorized and connected at least once, but the token can no longer be refreshed (provider-side revocation, expired refresh token, or a credential rotation). This is distinct from `pending_verification`, which means initial setup never completed.

`needs_reauth` is sticky: the health monitor and enable/disable toggles will not flip the client back to `healthy` or `unstable`, and the **Reconnect** action is disabled for it (reconnecting cannot help when the credential itself is dead). Only a human redoing consent clears it.

From the dashboard, open the client and click **Reauthorize**: Bifrost redoes the OAuth consent flow in a popup against the currently stored credentials, and on completion reconnects the client.

<Frame>
  <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-mcp-needs-reauth-reauthorize.png" alt="MCP client sheet showing the red needs_reauth badge and the Reauthorize button" />
</Frame>

The same flow is scriptable via `POST /api/mcp/client/{id}/reauthorize` (`{id}` = MCP client ID):

```bash theme={null}
curl -X POST http://localhost:8080/api/mcp/client/mcp_client_abc123/reauthorize
```

The response is the same `pending_oauth` payload the create flow returns (`oauth_config_id`, `authorize_url`, `expires_at`, `complete_url`, `status_url`, `next_steps`): open `authorize_url` in a browser, poll `status_url` until `authorized`, then POST `complete_url`. On completion the client reconnects and the response reads `"MCP client re-authorized and reconnected successfully"`.
