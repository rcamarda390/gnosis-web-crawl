---
title: "Codex CLI: Sign in with your identity provider (Enterprise) (cont. 4)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Codex CLI: Sign in with your identity provider (Enterprise) (cont. 4)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-4.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-6.md
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Codex CLI: Sign in with your identity provider (Enterprise) (cont. 4).

## Sign in with your identity provider (Enterprise) (cont. 4)

> [accordion] Okta
>
> Create an OIDC - OpenID Connect app of type Native Application with the
> Authorization Code and Refresh Token grant types, add the sign-in
> redirect URI http://127.0.0.1:43127/callback, and assign it to the same users
> and groups as your Bifrost SSO app. Okta matches redirect URIs exactly, so the
> port must equal redirect_port.
>
> Use the authorize and token URLs of a custom authorization server, such as
> default: https://<your-org>.okta.com/oauth2/<server-id>/v1/authorize and
> /v1/token. Its issuer must be the one set in Bifrost's Okta configuration,
> and the token's audience must match the Audience set in Bifrost, if any.
> The org authorization server (/oauth2/v1/...) does not work here, because
> Okta issues its access tokens for Okta's own APIs and does not support
> validating them elsewhere.
>
> A custom authorization server's access token carries only sub, uid, cid,
> and scp by default. Claims you added to the SSO app's ID token do not carry
> over. Under Security → API → Authorization Servers, open the server, go to
> Claims, and add these with Include in token type set to
> Access Token:
>
> | Name | Value type | Value |
> | - | - | - |
> | email | Expression | user.email |
> | groups | Groups | Matches regex .*, or the filter your SSO app uses |
> | The attribute your Bifrost role mappings read | Expression | For example user.bifrostRole |
>
> Set groups to the Groups value type. With Expression, Okta evaluates
> .* as an expression that yields nothing and leaves the claim out of the token
> without any error.
>
> The email claim matters even when roles come from somewhere else. On a
> custom authorization server, sub is the user's login, such as
> jane@example.com, while a user created by dashboard SSO is stored under the
> Okta user ID from the ID token. The sub lookup misses, and only email links
> the Codex sign-in to that user.
>
> Check the result on the server's Token Preview tab. Pick the Codex client,

## Sign in with your identity provider (Enterprise) (cont. 5)

> a user, the Authorization Code grant, and the scopes from requirements.toml.
> On the token tab, not id\_token, confirm that iss, aud, email,
> groups, and your role claim have the values Bifrost expects. If the preview
> reports no matching policy, add a rule under the server's Access Policies
> that covers the Codex client with the Authorization Code and Refresh Token
> grants.

Codex then sends two credentials on every request. The ChatGPT token stays in
Authorization and reaches ChatGPT unchanged; Bifrost forwards it only when
ChatGPT issued it. The identity provider token
travels in the auth-openid cookie. Bifrost validates it, attributes the
request to that user, and removes the cookie before forwarding. When
inference authentication is enforced, a missing or invalid cookie returns
401. The cookie name must be auth-openid.

> [!NOTE]
>
> This option needs a Codex build with native gateway OAuth, a browser, and a
> reachable loopback port. It covers model requests only, not MCP, plugins, or
> voice.

## Select a model

Pass the complete Bifrost model identifier when starting the session:

```bash theme={null}
bifrost run codex --model openai/gpt-5
bifrost run codex --model anthropic/claude-opus-4-6
```

Or, when starting Codex directly from a manually configured shell:

```bash theme={null}
codex --model openai/gpt-5
```

> [!WARNING]
>
> Codex's in-session /model picker uses Codex's model catalog, not Bifrost's
> /v1/models response. Provider-qualified Bifrost models may not appear there,
> and entering an arbitrary value after /model can leave the previous model
> active. Use /status to verify the model. For a model outside the picker, exit
> and relaunch with bifrost run codex --model provider/model.

The Bifrost launcher currently validates gateway connectivity and discovers the
permitted models, but it does not generate a Codex model-catalog file.
