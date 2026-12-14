---
title: "Per-User Headers: Editing the schema"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User Headers: Editing the schema."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-5.md
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User Headers: Editing the schema.

## Editing the schema

If the admin later changes per_user_header_keys (adds, removes, or renames a required header), all existing credentials for that MCP server flip to needs_update. End-users will see an mcp_auth_required payload on the next tool call and be sent back to the submission form to fill in the new schema. Their old values are preserved where the key still matches — the form pre-shows which keys are already on file (names only, never values). The retained admin discovery credential flips to needs_update too, which surfaces as a needs_reauth badge on the client until the admin re-runs verification with values for the new schema.

> [tab] Web UI
>
> 1. Open the MCP client in the MCP Gateway registry
> 2. Click Edit
> 3. Update Required Headers
> 4. Click Save
>
> End-user submission form mid-fill, with required header inputs and an admin-context block showing the names of static headers that will accompany the request
>
> Existing per-user rows flip to needs_update. The next tool call from each user triggers a fresh submission.

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/mcp/client/mcp_client_abc123 \
>   -H "Content-Type: application/json" \
>   -d '{
>     "per_user_header_keys": ["X-API-Key", "X-Tenant-ID", "X-Workspace"]
>   }'
> ```

## End-user submission flow

When an end-user hits the inline-401 URL, they land on /workspace/mcp-sessions/auth?flow=<id>&kind=headers:

1. The page shows:
   * Which MCP server is asking for values
   * Which identity the resulting credential will be bound to (VK name, signed-in user, or session ID)
   * One input per required header name
   * Any static admin headers (names only) so the user knows what context their values will accompany
2. The user fills in values and clicks Submit
3. Bifrost runs a one-time upstream verify against the live MCP client config
4. On success, the credential is persisted; the user sees a "Headers saved" confirmation and can close the tab
5. On failure (bad key, upstream rejected), the page shows the error and offers Retry

Per-user headers submission success state with a Headers saved confirmation message

### Connect before your first call

A user signed in to the dashboard doesn't have to wait for an inline-401 to enter their values. They can submit them up front, from the dashboard or the API:

* Dashboard: on Enterprise with SSO, Home → My access → MCP servers lists every MCP server the user can call. Connect opens a sheet with one input per required header; Bifrost checks the values with the server before saving them, and a rejection keeps the sheet open with the server's answer. When the admin later adds a required key, the row reads Needs update and Update keys reopens the sheet with the new key marked New.
* API: POST /api/mcp/sessions/connect with the server's client ID returns a submission flow ID and the header names it needs; send the values to PUT /api/mcp/per-user-headers/flows/{id}. See [Start a sign-in](by-subject/bifrost/mcp/bifrost-mcp-sessions.md).

The credential is bound to the user, the same as one submitted from an inline-401 link. Only an enabled server that has passed admin verification can be connected this way.

## Identity modes

Same model as [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — user > vk > session. A per-user-headers request with no identity is rejected with an inline-401 explaining the caller must send a VK, sign in, or set x-bf-mcp-session-id.

## Cross-gateway sharing

Header credentials are stored against an identity, not a gateway. The same identity reaching either gateway reuses the credential. See [Per-User OAuth — Cross-gateway sharing](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — the model is identical.
