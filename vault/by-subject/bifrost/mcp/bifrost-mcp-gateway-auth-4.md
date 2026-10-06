---
title: "Gateway Authentication: Token Lifetime & Revocation"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gateway Authentication: Token Lifetime & Revocation."
relates_to: ["bifrost-mcp-gateway-auth", "bifrost-mcp-gateway-auth-3", "bifrost-mcp-gateway-auth-5"]
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gateway Authentication: Token Lifetime & Revocation.

## Token Lifetime & Revocation

* **Access tokens** are JWTs valid for `access_token_ttl` (default 600s). On every `/mcp` request Bifrost validates the JWT (signature, expiry, issuer, and audience) and confirms the bound identity still exists: a user-mode token is rejected with `401` when the user is gone, and a vk-mode token resolves to its key, which governance refuses with `403` when it is inactive or expired, the same way the inference endpoints refuse it. The identity check reads an in-memory cache, so in the common case it adds no database round-trip (vk-mode falls back to a single store lookup only on a cache miss).
* **Refresh tokens** rotate on each use and have no fixed expiry. A token is invalidated by rotation, by the bound virtual key or user becoming inactive or deleted, or by an explicit revoke.
* An explicit revoke marks the grant's refresh-token row revoked, so renewals stop immediately — but it does **not** remove the bound identity, so the identity check still passes and the already-issued access token keeps working until it expires. Lower `access_token_ttl` to shorten that window.
* **Deleting** the bound virtual key or user is stronger than revoking a grant: it revokes the grant immediately *and* the identity check rejects the grant's already-issued access token on its next `/mcp` request, instead of letting it live out its TTL.
* Enabling `disable_vk_identity` (require identity-provider login) cuts off all **virtual-key**–mode grants immediately — they are rejected at `/mcp` and denied on refresh — so those clients must re-authenticate as a user. Only applies in `oauth` mode with an identity provider configured.
* Enabling `enforce_auth_on_inference` blocks session-mode (anonymous) tokens at `/mcp`, but does **not** delete or invalidate their grants — the grants remain in the database and become valid again if enforcement is later disabled. To remove a session-mode grant permanently, revoke it on the **OAuth Grants** page.

***

## Discovery Endpoints

When discovery is enabled (`both` or `oauth`), Bifrost serves the standard documents MCP clients fetch automatically:

| Endpoint | Purpose |
| - | - |
| `GET /.well-known/oauth-protected-resource` | Protected resource metadata (RFC 9728) |
| `GET /.well-known/oauth-authorization-server` | Authorization server metadata (RFC 8414) |
| `GET /.well-known/jwks.json` | Public signing keys for JWT verification (RFC 7517) |

In `headers` mode these endpoints return `404`.

***

## Discovery returns 404

**Symptom:** A client can't discover the authorization server; `.well-known` endpoints return `404`.
**Cause:** `mcp_server_auth_mode` is `headers`, so the OAuth surface is disabled.
**Fix:** Set the mode to `both` or `oauth`.

## Header credential rejected on /mcp

**Symptom:** A virtual key or API key that worked before now gets a `401`.
**Cause:** `mcp_server_auth_mode` is `oauth`, which accepts JWTs only.
**Fix:** Use `both` to accept header credentials alongside OAuth.

## Key refused with 403 on /mcp

**Symptom:** A request with a valid virtual key gets `403` with `virtual key is inactive` or `virtual key has expired`.
**Cause:** The key authenticated, but governance refuses it, exactly as it would on an inference request.
**Fix:** Reactivate the key or extend its expiry; the change applies on the next `/mcp` request.

## Conflicting credentials on /mcp

**Symptom:** `conflicting credentials: an OAuth token and a virtual key header were both provided`.
**Cause:** The client completed an OAuth flow but is also configured with a VK header, so both arrive on one request. Claude Code does this in `both` mode when the VK is set under `x-bf-vk` / `X-Api-Key` instead of `Authorization`.
**Fix:** Send only one credential — remove the VK header, or configure it as `Authorization: Bearer <vk>` so the client uses header auth and skips OAuth.

## Client keeps re-opening the browser

**Symptom:** The consent flow runs on every connection.
**Cause:** The client isn't persisting its tokens, or its refresh token was revoked.
**Fix:** Confirm the client stores its credentials; check the **OAuth Grants** page to see whether the grant was revoked.
