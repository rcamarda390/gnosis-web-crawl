---
title: "Cross App Access (ID-JAG): Setup (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cross App Access (ID-JAG): Setup (cont. 2)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access-4.md
---

# Cross App Access (ID-JAG)

> Source: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cross App Access (ID-JAG): Setup (cont. 2).

## Setup (cont. 2)

| Field | Required | Description |
| - | - | - |
| token_exchange.resource_assertion_audience | No | aud of the client assertion, for servers that expect their issuer URL rather than the token endpoint. Okta and Microsoft Entra expect the token endpoint, the default. Requires resource_private_key. Must be an https URL; plain http is accepted only on a loopback host (localhost, 127.x.x.x or [::1]), for local testing. |
| token_exchange.resource_token_endpoint | No | The upstream token endpoint. When empty, Bifrost discovers it from the audience's own authorization server metadata, never from what the MCP server advertises: the metadata's issuer must equal the audience, and it must list the jwt-bearer grant. Set it for a server whose metadata names a different issuer. Changing audience or this field requires re-entering the resource client secret or private key. |
| token_exchange.resource | No | Resource indicator sent to Okta. Set it only when the resource connection in Okta defines a resource indicator; Okta rejects one it does not expect. Omitted by default. |
| token_exchange.authorization_server_url | No | Overrides where the ID-JAG is requested. Leave it empty for Okta: Bifrost already sends the request to the org authorization server, the only one that issues ID-JAGs, even when SSO uses a custom authorization server. Takes an issuer URL, from which the token endpoint is derived, or a full token endpoint URL ending in /token, which is used as is. |

## Token lifetime and revocation

* Okta limits Cross App Access to 250 ID-JAGs per user, per resource app, per month. Bifrost asks Okta for a new ID-JAG only when the one it holds for that user and server has expired or was refused upstream; an expired upstream token is renewed by re-presenting the held ID-JAG. The ID-JAG's lifetime, not the upstream token's, sets how many Bifrost spends.
* Removing a user's assignment in Okta stops new ID-JAGs immediately. An upstream token already issued keeps working until it expires, and a held ID-JAG until the upstream server refuses it or it expires.
* When a tool call is rejected with 401, Bifrost always drops both the cached token and the held ID-JAG and runs both exchanges again, so Okta re-evaluates its policy. Whether the failed call is retried depends on the tool: one the server marks as read-only, idempotent or non-destructive is retried once with the new token. Any other tool, including one with no annotations, gets the 401 back while the exchanges run in the background, and the next call uses the new token.
* Verifying a client always runs both exchanges, so an admin can confirm Okta's current policy. Verification stores the admin's upstream token, and the Okta refresh token when there is one, so Bifrost can discover the server's tools. When that upstream token expires, Bifrost first re-presents an ID-JAG it holds for the admin while one is still valid; verification's own ID-JAG is not kept, so each verification asks Okta afresh. After that, it renews from the admin's live Bifrost SSO session, falling back to the retained refresh token only when the admin has no session. A failed session lookup is retried later rather than falling back. Identity providers that rotate refresh tokens invalidate that retained copy at the admin's next session refresh, which is why the live session comes first. If the admin has no session and verified with only an ID token, the credential cannot renew and the client asks to be verified again when it expires.
