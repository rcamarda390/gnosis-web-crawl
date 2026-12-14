---
title: "OAuth 2.0 Authentication: Provider snippets"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Provider snippets."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-10.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-12.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Provider snippets.

## Provider snippets

### GitHub

> [tab] Configuration
>
> ```json theme={null}
> {
>   "oauth_config": {
>     "client_id":     "your-github-app-id",
>     "client_secret": "your-github-app-secret",
>     "authorize_url": "https://github.com/login/oauth/authorize",
>     "token_url":     "https://github.com/login/oauth/access_token",
>     "scopes":        ["repo", "user"]
>   }
> }
> ```

> [tab] Provider setup
>
> 1. GitHub → Settings → Developer settings → OAuth Apps → New OAuth App
> 2. Homepage URL: https://your-bifrost-domain.com
> 3. Authorization callback URL: https://your-bifrost-domain.com/api/oauth/callback (include the server.base_path prefix if Bifrost is served under one, for example https://your-bifrost-domain.com/bifrost/api/oauth/callback)
> 4. Copy Client ID and generate a Client Secret
> 5. Paste into the Bifrost config above

### Google

> [tab] Configuration
>
> ```json theme={null}
> {
>   "oauth_config": {
>     "client_id":     "your-google-client-id.apps.googleusercontent.com",
>     "client_secret": "your-google-client-secret",
>     "authorize_url": "https://accounts.google.com/o/oauth2/v2/auth",
>     "token_url":     "https://oauth2.googleapis.com/token",
>     "scopes":        ["openid", "email", "profile"]
>   }
> }
> ```

> [tab] Provider setup
>
> 1. [Google Cloud Console](https://console.cloud.google.com) → create a project
> 2. Configure the OAuth consent screen
> 3. Create an OAuth 2.0 Client ID (Web application)
> 4. Add https://your-bifrost-domain.com/api/oauth/callback (with the server.base_path prefix, if any) to Authorized redirect URIs
> 5. Copy Client ID + Client Secret into the Bifrost config above

## Public URL configuration

The redirect_uri Bifrost registers and the consent URLs it builds are derived from the request Host header by default. Behind a reverse proxy, override them with:

* mcp_external_client_url — public base URL Bifrost uses both for the consent pages it surfaces and as the redirect_uri registered with upstream providers. Include the server.base_path prefix if Bifrost is served under one; it is used as given.

See [Reverse Proxy configuration →](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) for the full reference.

> [!WARNING]
>
> Changing mcp_external_client_url after an upstream provider has been registered breaks already-authorized clients registered through DCR or by hand. Upstream providers lock the redirect_uri to whatever was registered during DCR. To recover a DCR client, use Reauthorize with a new client so Bifrost registers again with the new URL (plain reauthorization reuses the registered client and cannot fix the mismatch). For manually registered credentials, add the new redirect URI at the provider's dashboard, then reauthorize. Clients using the client metadata document Bifrost serves need no action: their client ID follows the new address at the next sign-in, and existing sessions sign in again. If you host the document yourself, publish it again with the new callback, or sign-in fails with a redirect URI mismatch.
