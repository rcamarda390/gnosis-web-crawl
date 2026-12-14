---
title: "Token Exchange (On-Behalf-Of): Setup"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): Setup."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-6.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): Setup.

## Setup

Each MCP client scopes its own exchange: which resource (audience) the token is minted for, and which IdP application performs the exchange.

> [tab] Web UI
>
> MCP client form with Auth Type set to Token Exchange, showing the audience, exchange client ID/secret, and scopes fields
>
> 1. Navigate to MCP Gateway in the sidebar
> 2. Click New MCP Server
> 3. Pick HTTP as the connection type, fill in the Connection URL
> 4. Set Auth Type to Token Exchange (On-Behalf-Of) — only shown when an identity provider is configured
> 5. Fill in:
>    * Audience — the resource identifier this server is registered as at your identity provider (e.g. api://jira-mcp for Okta/Auth0/Keycloak). For Microsoft Entra ID, this is the resource app's Application (client) ID — a bare GUID, not the api://... Application ID URI shown under "Expose an API"; see Audience mismatch below for why
>    * Exchange application — Dedicated application (default) or Identity provider application. Pick the latter, which reuses your SSO login application's credentials, if your provider requires it — Microsoft Entra ID always does; see Prerequisites
>    * Exchange Client ID (required) / Exchange Client Secret (optional for public clients) — only shown when Dedicated application is selected
>    * Authorization Server URL (optional) — only needed if this audience is registered on a different Authorization Server than your SSO login uses; see Okta: per-resource Authorization Server

## Setup (cont. 1)

>    * Scopes (optional, comma-separated) — include offline_access where your identity provider supports it, so exchanges issue refresh tokens and the retained admin discovery credential stays self-renewing. For Microsoft Entra ID specifically: offline_access is the *only* additional scope that combines with the audience's default resource access — leave it as the sole entry to keep both; any other scope here replaces the default resource scope entirely rather than adding to it, and Entra rejects a .default + custom-scope combination outright — if you need narrower, specific permissions instead of the audience's default access, list only named resource scopes here (e.g. api://jira-mcp/access_as_user), with no .default entry at all
> 6. Click Create. Bifrost exchanges the access token from *your own* Bifrost sign-in, verifies the upstream connection, and discovers tools. If your sign-in has expired, the create fails and asks you to sign in to Bifrost again
