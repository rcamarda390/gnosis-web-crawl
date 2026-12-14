---
title: "Token Exchange (On-Behalf-Of): Okta: per-resource Authorization Server"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): Okta: per-resource Authorization Server."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-4.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): Okta: per-resource Authorization Server.

## Okta: per-resource Authorization Server

Skip this section if your exchange application's audience is registered on the same Authorization Server your SSO login uses — the defaults just work. If you followed Okta's own guidance and created a separate Custom Authorization Server for the resource (e.g. one per MCP server, or one shared "internal APIs" server distinct from your SSO login's server), all three of the following are required:

1. Point the exchange at that Authorization Server explicitly. Set token_exchange.authorization_server_url to its issuer URL (e.g. https://your-domain.okta.com/oauth2/your-auth-server-id). Without this, Bifrost sends the exchange request to the same Authorization Server your SSO login uses — which has never heard of an audience registered on a different one, and Okta rejects it with invalid_target: Token Exchange requests must include a valid audience of the authorization server.
2. Register your SSO login's Authorization Server as a Trusted Server on the resource's Authorization Server: Security → API → (the resource's Authorization Server) → Trusted servers → Add Server, and add the Authorization Server your SSO login uses (often default). Without this, Okta rejects the caller's identity token as an untrusted subject with invalid_request: 'subject_token' is invalid — the audience and endpoint can be entirely correct and this still fails, since it's a separate cross-server trust check.
3. Define a custom scope on that Authorization Server and include it in token_exchange.scopes. Standard OIDC scopes (openid, profile, email, offline_access) aren't valid for a service-app token exchange — Okta rejects the request with invalid_scope: ... 'scope' must be provided if none is set, or rejects an OIDC scope outright. Add a scope under Security → API → (the resource's Authorization Server) → Scopes → Add Scope (e.g. your-resource.access), grant it to the exchange application in that Authorization Server's Access Policy, and list it in scopes.

## Okta: per-resource Authorization Server (cont. 1)

Also check that Okta's DPoP (sender-constrained tokens) requirement is off for the exchange application — Bifrost's token exchange sends plain bearer tokens, not DPoP-proofed ones. If your org enforces DPoP by default, disable it specifically for this application under its General settings, or the token request fails with invalid_dpop_proof: The DPoP proof JWT header is missing.
