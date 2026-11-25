---
title: "Codex CLI: Sign in with your identity provider (Enterprise)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Codex CLI: Sign in with your identity provider (Enterprise)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-2.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-4.md
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Codex CLI: Sign in with your identity provider (Enterprise).

## Sign in with your identity provider (Enterprise)

Bifrost Enterprise also supports the guide's native gateway OAuth option. Each
person signs in to your identity provider from Codex, so requests are
attributed to them and their user budgets, rate limits, and access profile
apply. No virtual key is needed, and the token expires and refreshes as with
any other sign-in.

Codex runs the whole sign-in against your identity provider. Bifrost takes no
part in it and only validates the token Codex sends afterwards against the
SSO provider set up under Governance → User Provisioning.

1. In your identity provider, register a public client with PKCE and add the
   loopback redirect http://127.0.0.1:43127/callback. Use the port you set as
   redirect_port below. On Okta, this is a native app. On Entra, add the
   redirect to the app registration Bifrost already uses for SSO, as described
   below. Codex cannot hold a client secret, so identity providers that require
   one on the token exchange, such as Google, do not work.
2. Point Codex at that client in requirements.toml, using your identity
   provider's authorize and token URLs:

```toml theme={null}
model_provider = "bifrost"

[model_providers.bifrost]
name = "Bifrost"
base_url = "https://gateway.example.com/chatgpt_passthrough/backend-api/codex"
wire_api = "responses"
requires_openai_auth = true
supports_websockets = true

[model_providers.bifrost.gateway_oauth]
authorization_url = "https://your-org.okta.com/oauth2/default/v1/authorize"
token_url = "https://your-org.okta.com/oauth2/default/v1/token"
client_id = "your-codex-client-id"
scopes = ["openid", "email", "profile", "offline_access"]
delivery = { kind = "cookie", name = "auth-openid" }
redirect_port = 43127
```

## Sign in with your identity provider (Enterprise) (cont. 1)

The example uses an Okta custom authorization server. client_id is the public
client from step 1. On Okta that is the native app you created for Codex, not
the app Bifrost uses for SSO. Include the scopes your SSO login requests, and
offline_access where your identity provider needs it to issue refresh
tokens, so Codex can refresh instead of sending people back to the browser.

Codex sends the identity provider's access token, not the ID token, so it has
to pass the checks of the SSO provider configured in Bifrost. The issuer
must match the SSO provider's issuer URL, and when the SSO provider sets an
audience, the token's aud must equal it. For an Okta custom authorization
server that audience is usually api://default.

Bifrost then reads the user and their role from that same access token, not
from the ID token your dashboard login uses. It looks up an existing user by
sub, then by the email claim. It resolves the role from the claims your SSO
provider's role mappings read, and teams from the groups claim. A token with
no role claim keeps the user's current Bifrost role, so a person who already
signed in to the dashboard only needs email in the token. A person with no
Bifrost role and no role claim in the token gets 403. Identity providers
often leave email, groups, and custom attributes out of access tokens by
default, so check what yours issues before rolling this out.
