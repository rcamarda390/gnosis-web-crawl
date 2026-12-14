---
title: "OAuth 2.0 Authentication: Reauthorizing with a new client (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Reauthorizing with a new client (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-9.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-11.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Reauthorizing with a new client (cont. 1).

## Reauthorizing with a new client (cont. 1)

The same flow is scriptable via POST /api/mcp/client/{id}/reregister ({id} = MCP client ID):

```bash theme={null}
curl -X POST http://localhost:8080/api/mcp/client/mcp_client_abc123/reregister
```

The response is the same pending_oauth payload as reauthorize, plus registered_client_id and previous_client_id so you can confirm which client the consent you are about to complete belongs to. Drive it identically: open authorize_url, poll status_url until authorized, then POST complete_url.

It is a separate endpoint rather than a flag on reauthorize because the two differ in what they destroy, and that difference belongs somewhere access control and audit logs can see it.

Error cases: 400 if the client's auth_type is not OAuth-based, if it never completed initial authorization (use initiate-verification instead), if the OAuth config has no registration_url (the provider offers nowhere to register, so only a manually issued client_id can be used), or if the provider refuses the registration request (answers it with a 4xx); 404 for an unknown ID; 503 when no OAuth provider is configured. A provider that cannot be reached, or that answers with a 5xx, is a 500: nothing in the request was wrong, and nothing was registered or changed, so it is safe to retry. So is a 500 whose message starts failed to persist the newly registered oauth client: Bifrost is unchanged (the stored client_id and every token are as they were), but the provider did register a replacement before the local store failed, so it holds a registration Bifrost will never use, and each retry adds one more. Bifrost cannot delete those; remove them at the provider if it lists registered clients.

## Reauthorizing with a new client (cont. 2)

> [!WARNING]
>
> One 500 is not safe to retry. The replacement client is registered and stored before the consent flow is opened, and a registration made at the provider cannot be undone. If opening the flow then fails, the new client_id is already installed and every token bound to the config is already needs_reauth. The error message says so and names both client_ids.
>
> Do not call reregister again from that state, because it would register yet another client. Call reauthorize instead: it runs consent against whatever client is stored, which is now the replacement.

## Revoke

```bash theme={null}
curl -X DELETE http://localhost:8080/api/oauth/config/oauth_cfg_abc123
```

This deletes the stored token from Bifrost and marks the OAuth configuration revoked (the config row is kept, not deleted). Bifrost does not call the upstream provider's revocation endpoint — revoke at the provider's dashboard if you need the upstream token invalidated there.
