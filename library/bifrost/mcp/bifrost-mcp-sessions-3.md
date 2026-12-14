---
title: "MCP Sessions: Start a sign-in"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Sessions: Start a sign-in."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-sessions.md
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-4.md
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Sessions: Start a sign-in.

## Start a sign-in

A signed-in user can start their own sign-in to a per-user server before any tool call asks for one; on Enterprise with SSO, Home → My access → MCP servers does this from the dashboard. Over the API:

```bash theme={null}
curl -X POST http://localhost:8080/api/mcp/sessions/connect \
  -H "Authorization: Bearer <user-session-token>" \
  -H "Content-Type: application/json" \
  -d '{"mcp_client_id": "<client-id>", "origin": "home"}'
```

* Per-user OAuth answers {"kind": "oauth", "flow_id": "...", "authorize_url": "..."}. Open authorize_url in the browser. With origin set to home, the OAuth callback returns the browser to Home instead of the standalone success page, adding sign_in=connected or sign_in=failed, mcp_client_id and, on failure, error. A pending sign-in for the same user and server is reused rather than duplicated.
* Per-user headers answers {"kind": "headers", "flow_id": "...", "required_header_keys": [...], "missing_header_keys": [...]}. Send the values to PUT /api/mcp/per-user-headers/flows/{flow_id}. missing_header_keys names the required keys the user's saved credential lacks, such as keys an admin added since they last submitted. It is empty on a first connect, so build the form from required_header_keys.

| Status | When |
| - | - |
| 400 | mcp_client_id is missing or origin is not a known page |
| 403 | No signed-in user |
| 404 | The server does not exist, or the user cannot call it |
| 409 | The server is disabled, awaits admin verification, or does not take a caller's own credential (per_user_oauth or per_user_headers); or, for OAuth, another sign-in replaced this one while it was starting (try again) |
| 503 | The OAuth or per-user headers provider is not configured |

The credential lands in this table like any other, bound to the user.

## Complete authentication (Pending)

Available on pending flow rows. Just sends the user back to the auth URL (OAuth consent or headers submission depending on the flow's kind) so they can finish what they started.

## Revoke

Available on credential rows and on stale pending flows. Hard-deletes the row. On a server with Per-Caller Discovery on, revoking a user's or virtual key's credential also deletes the discovery made with it, so their next request offers the server's connect tool instead of its tools. A session-bound credential has no discovery to delete.

For pending OAuth flows, the corresponding flow row is removed first to close the race where an upstream callback could mint a brand-new token after revoke.

> [!NOTE]
>
> Bifrost does not call the upstream provider's /revoke endpoint when you click Revoke. Per-user OAuth doesn't store a per-server revocation endpoint, so revocation is local to Bifrost only. If you want the upstream provider to invalidate the token too, revoke it from the provider's dashboard (GitHub Settings → Authorized OAuth Apps, etc.). Per-user-headers credentials never call an upstream revoke — the headers are just stored values.
