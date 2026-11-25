---
title: "Codex CLI: Sign in with your identity provider (Enterprise) (cont. 2)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Codex CLI: Sign in with your identity provider (Enterprise) (cont. 2)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-3.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-5.md
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Codex CLI: Sign in with your identity provider (Enterprise) (cont. 2).

## Sign in with your identity provider (Enterprise) (cont. 2)

> [accordion] Microsoft Entra ID
>
> Entra issues the access token for whichever API the requested scopes belong
> to. With only openid, email, and profile, that API is Microsoft Graph, and
> Bifrost rejects the token because its audience is Graph and its issuer is the
> v1 sts.windows.net one. Codex has to request a scope that Bifrost's own app
> registration defines.
>
> In the [Microsoft Entra admin center](https://entra.microsoft.com), open
> App registrations and select the app Bifrost uses for SSO.
>
> 1. Under Expose an API, set the Application ID URI to the default
>    api://<client-id> if it is empty, then select Add a scope. Name it
>    access_as_user, set Who can consent to Admins and users, and save.
>
> 2. Under Manifest, add the loopback redirect as a public client redirect
>    URI and set the access token version to 2 inside the api object, so the
>    token's issuer is https://login.microsoftonline.com/<tenant-id>/v2.0 and
>    its audience is the client ID. The portal's Redirect URIs field rejects
>    http loopback addresses, so the manifest is the only place to add it.
>    Entra ignores the port only for localhost, so the port must equal
>    redirect_port:
>
>    ```json theme={null}
>    "api": {
>        "requestedAccessTokenVersion": 2,
>    ```
>
>    ```json theme={null}
>    "publicClient": {
>        "redirectUris": ["http://127.0.0.1:43127/callback"]
>    },
>    ```
>
> 3. Under Token configuration, select Add optional claim, choose the
>    Access token type and add email, so Bifrost can match the token to an
>    existing user. Accept the Microsoft Graph permission prompt if one appears.
>    Entra fills email only for users with a mail address.
>
> 4. Optionally, under API permissions, add the delegated access_as_user
>    permission from My APIs and grant admin consent, so users do not see a
>    consent prompt on first sign-in.
>
> Then point Codex at Entra with the scope you created:
>
> ```toml theme={null}

## Sign in with your identity provider (Enterprise) (cont. 3)

> [model_providers.bifrost.gateway_oauth]
> authorization_url = "https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/authorize"
> token_url = "https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/token"
> client_id = "<client-id>"
> scopes = ["openid", "email", "profile", "offline_access", "<client-id>/access_as_user"]
> delivery = { kind = "cookie", name = "auth-openid" }
> redirect_port = 43127
> ```
>
> The scope names the API by its client ID rather than by api://<client-id>.
> Codex signs in with the same app it requests the scope from, and Entra issues
> a token an app requests for itself only when the API is named by its client
> ID. Because Codex uses Bifrost's SSO app, the token's audience already matches
> and Bifrost's Entra configuration needs no Audience.
