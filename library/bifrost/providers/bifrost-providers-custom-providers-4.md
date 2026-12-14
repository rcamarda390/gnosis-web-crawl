---
title: "Custom Providers: Authentication (OAuth-minted keys)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Providers: Authentication (OAuth-minted keys)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-providers.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-3.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-5.md
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Providers: Authentication (OAuth-minted keys).

## Authentication (OAuth-minted keys)

A custom provider on the openai base normally carries a static API key in each key's value. Upstreams that sit behind an identity provider and issue short-lived access tokens can instead be given an oauth_key_config on the key: leave value empty and Bifrost obtains the token from the token endpoint, sends it as the bearer, caches it per credential, collapses concurrent requests onto one mint, and refreshes it a minute before it expires. A rejected credential is backed off rather than retried on every request. The same machinery serves Databricks OAuth M2M; it applies to the standard openai provider too.

Two grants are supported:

* client_credentials (RFC 6749 §4.4): a client ID and secret, sent as HTTP Basic auth by default or as form fields with auth_style: "body".
* jwt_bearer (RFC 7523): Bifrost signs a JWT assertion (iss, sub, aud, iat, nbf, exp, jti) with your RSA or EC private key and exchanges it for a token.

A non-empty value always wins, so a key can carry both while you migrate. oauth_key_config is only accepted on openai and on custom providers whose base is openai; elsewhere it is refused at configuration time rather than silently ignored.

> [tab] Using Web UI
>
> 1. Open the custom provider under Providers and click Add Key
> 2. Under Authentication Method choose OAuth (minted token)
> 3. Pick the grant, enter the Token URL, then the client ID and secret (client credentials) or the private key, issuer and audience (JWT bearer)
> 4. Add scopes if the identity provider needs them, then save
>
> The stored key shows the token URL in plain text and masks the client secret and private key, like every other credential.

## Authentication (OAuth-minted keys) (cont. 1)

> [tab] Using API
>
> ```bash theme={null}
> # Client credentials
> curl --location 'http://localhost:8080/api/providers/acme-llm/keys' \
> --header 'Content-Type: application/json' \
> --data '{
>     "name": "acme-oauth",
>     "models": ["*"],
>     "weight": 1.0,
>     "oauth_key_config": {
>         "grant_type": "client_credentials",
>         "token_url": "https://idp.acme.example/oauth2/token",
>         "client_id": "env.ACME_CLIENT_ID",
>         "client_secret": "env.ACME_CLIENT_SECRET",
>         "scopes": ["inference"]
>     }
> }'
>
> # JWT bearer
> curl --location 'http://localhost:8080/api/providers/acme-llm/keys' \
> --header 'Content-Type: application/json' \
> --data '{
>     "name": "acme-jwt",
>     "models": ["*"],
>     "weight": 1.0,
>     "oauth_key_config": {
>         "grant_type": "jwt_bearer",
>         "token_url": "https://idp.acme.example/oauth2/token",
>         "private_key": "env.ACME_PRIVATE_KEY",
>         "issuer": "svc-bifrost",
>         "audience": "https://idp.acme.example/oauth2/token",
>         "signing_algorithm": "ES256"
>     }
> }'
> ```

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "acme-llm": {
>       "custom_provider_config": {
>         "base_provider_type": "openai"
>       },
>       "network_config": {
>         "base_url": "https://llm.acme.example/v1"
>       },
>       "keys": [
>         {
>           "name": "acme-oauth",
>           "models": ["*"],
>           "weight": 1.0,
>           "oauth_key_config": {
>             "grant_type": "client_credentials",
>             "token_url": "https://idp.acme.example/oauth2/token",
>             "client_id": "env.ACME_CLIENT_ID",
>             "client_secret": "env.ACME_CLIENT_SECRET",
>             "scopes": ["inference"],
>             "audience": "api://acme-llm"
>           }
>         }
>       ]
>     }
>   }
> }
> ```

#### oauth_key_config reference
