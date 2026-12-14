---
title: "Token Exchange (On-Behalf-Of): Microsoft Entra ID: known setup gotchas"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): Microsoft Entra ID: known setup gotchas."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-5.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): Microsoft Entra ID: known setup gotchas.

## Microsoft Entra ID: known setup gotchas

Entra's OBO flow surfaces several sharp edges that don't show up with Okta/Auth0/Keycloak. All of these were hit while setting up a real tenant end-to-end; fix them in this order if you see the matching error.

1. Set token_exchange.use_idp_credentials: true. This is not optional for Entra — see the warning in Prerequisites above for why a dedicated exchange application structurally cannot work. client_id/client_secret are ignored once this is set; leave them unset.
2. Token issuer mismatch — oidc: id token issued by a different provider. Whether an app's tokens use the v1 issuer (https://sts.windows.net/<tenant>/) or the v2 issuer (https://login.microsoftonline.com/<tenant>/v2.0) is controlled by the resource app's manifest, not by which endpoint you called. If your MCP server validates against the v2 issuer (the standard OIDC discovery shape) but gets v1 tokens, open the resource app's registration → Manifest → set "requestedAccessTokenVersion": 2 under the api block → Save.
3. Audience mismatch — oidc: expected audience "api://..." got ["..."]. Once an app issues v2 tokens, its access tokens carry the app's client ID (bare GUID) in aud, not the api://... Application ID URI you registered — even though you requested the scope using the URI form. Set token_exchange.audience (and the MCP server's own audience-validation config) to the bare GUID, not api://<guid>.
4. AADSTS240002: Input id_token cannot be used as 'urn:ietf:params:oauth:grant-type:jwt-bearer' grant. The assertion Entra's OBO endpoint accepts must be an access token, never an id_token. Bifrost's SSO session already stores the right one for real caller traffic; this only bites when hand-crafting a token for manual testing — if you hit it, you grabbed the id_token instead of the access_token.

## Microsoft Entra ID: known setup gotchas (cont. 1)

5. AADSTS501461: AcceptMappedClaims is only supported for a token audience matching the application GUID.... If your SSO app has custom claims mapping enabled (acceptMappedClaims: true in its manifest — typically on if you're mapping roles/groups claims for SCIM attribute mappings), requesting an access token audienced to that app's own api://<guid> Application ID URI is rejected outright. This only comes up when manually minting a test token against the SSO app's own scope (e.g. <client-id>/access_as_user, not api://<client-id>/access_as_user — Entra treats an app's own client ID as an implicit alternate resource identifier alongside its App ID URI, and that form isn't subject to the same restriction); Bifrost's own runtime exchange isn't affected.
6. Adding a scope silently drops resource access. Entra's .default scope (what audience builds by default) cannot be combined with other delegated scopes — Microsoft's own OBO docs are explicit about this (AADSTS70011 otherwise). Bifrost handles the one documented exception automatically: scopes: ["offline_access"] combines with the default (<audience>/.default offline_access) rather than replacing it. Any other scope you configure fully replaces the default instead, per Entra's own rule — there is no way to request .default alongside a named custom scope in the same call. If you need narrower, specific permissions rather than everything .default grants, expose named scopes on the resource app (Expose an API → Add a scope) and list only those in scopes, without .default at all.
