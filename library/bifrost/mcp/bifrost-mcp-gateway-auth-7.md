---
title: "Gateway Authentication: Token Lifetime & Revocation (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: Token Lifetime & Revocation (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-6.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-8.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: Token Lifetime & Revocation (cont. 1).

## Token Lifetime & Revocation (cont. 1)

* An explicit revoke marks the grant's refresh-token row revoked, so renewals stop immediately — but it does not remove the bound identity, so the identity check still passes and the already-issued access token keeps working until it expires. Lower access_token_ttl to shorten that window.
* Deleting the bound virtual key or user is stronger than revoking a grant: it revokes the grant immediately *and* the identity check rejects the grant's already-issued access token on its next /mcp request, instead of letting it live out its TTL.
* Enabling disable_vk_identity (require identity-provider login) cuts off all virtual-key–mode grants immediately — they are rejected at /mcp and denied on refresh — so those clients must re-authenticate as a user. Only applies in oauth mode with an identity provider configured.
* Enabling enforce_auth_on_inference blocks session-mode (anonymous) tokens at /mcp, but does not delete or invalidate their grants — the grants remain in the database and become valid again if enforcement is later disabled. To remove a session-mode grant permanently, revoke it on the OAuth Grants page.

## Discovery Endpoints

When discovery is enabled (both or oauth), Bifrost serves the standard documents MCP clients fetch automatically:

| Endpoint | Purpose |
| - | - |
| GET /.well-known/oauth-protected-resource | Protected resource metadata (RFC 9728) |
| GET /.well-known/oauth-authorization-server | Authorization server metadata (RFC 8414) |
| GET /.well-known/jwks.json | Public signing keys for JWT verification (RFC 7517) |

In headers mode these endpoints return 404, as do the issuance endpoints /oauth2/register, /oauth2/authorize and /oauth2/token. Discovery responses are sent with Cache-Control: no-store so a shared cache or CDN in front of Bifrost never serves a stored copy.

Client registration bounds its free-text fields: client_name up to 2048 bytes, scope up to 4096 bytes, and at most 32 redirect_uris of up to 2048 bytes each. The authorize request bounds state to 8192 bytes. Anything larger is refused with 400 before any state is stored.

## Browser Clients

Browser-based MCP clients send an Origin header, and Bifrost checks it on every request to the MCP gateway. This stops a web page you happen to visit from reaching a gateway on your network or machine. Clients that send no Origin, such as CLI, desktop and server-side clients, are not affected.

| Inference auth | Allowed origins |
| - | - |
| Off (enforce_auth_on_inference: false) | Localhost origins, and origins listed in allowed_origins by name or pattern. The "*" entry does not count. |
| On | allowed_origins as configured, including "*". Localhost origins are always allowed. |

```json theme={null}
{
  "client": {
    "allowed_origins": ["https://inspector.example.com", "https://*.example.com"]
  }
}
```

## Discovery returns 404

Symptom: A client can't discover the authorization server; .well-known endpoints return 404.
Cause: mcp_server_auth_mode is headers, so the OAuth surface is disabled.
Fix: Set the mode to both or oauth.

Cause: Bifrost is served under a path prefix and the proxy only forwards that prefix. For an issuer such as https://bifrost.example.com/bifrost, clients fetch https://bifrost.example.com/.well-known/oauth-authorization-server/bifrost at the host root.
Fix: Forward /.well-known/ to Bifrost too; see [Serving under a path prefix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md).

## Header credential rejected on /mcp

Symptom: A virtual key or API key that worked before now gets a 401.
Cause: mcp_server_auth_mode is oauth, which accepts JWTs only.
Fix: Use both to accept header credentials alongside OAuth.

## Key refused with 403 on /mcp

Symptom: A request with a valid virtual key gets 403 with virtual key is inactive or virtual key has expired.
Cause: The key authenticated, but governance refuses it, exactly as it would on an inference request.
Fix: Reactivate the key or extend its expiry; the change applies on the next /mcp request.
