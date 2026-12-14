---
title: "OAuth Client Credentials: Setup (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/client-credentials.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth Client Credentials: Setup (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials-3.md
---

# OAuth Client Credentials

> Source: https://docs.getbifrost.ai/mcp/auth/client-credentials.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth Client Credentials: Setup (cont. 1).

## Setup (cont. 1)

> [tab] config.json
>
> With a client secret:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "billing",
>         "connection_type": "http",
>         "connection_string": "https://mcp.billing.example.com/mcp",
>         "auth_type": "client_credentials",
>         "tools_to_execute": ["*"],
>         "client_credentials": {
>           "client_id": "env.BILLING_MCP_CLIENT_ID",
>           "client_secret": "env.BILLING_MCP_CLIENT_SECRET",
>           "scopes": ["invoices:read"]
>         }
>       }
>     ]
>   }
> }
> ```
>
> With a private key:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "billing",
>         "connection_type": "http",
>         "connection_string": "https://mcp.billing.example.com/mcp",
>         "auth_type": "client_credentials",
>         "tools_to_execute": ["*"],
>         "client_credentials": {
>           "client_id": "bifrost-gateway",
>           "private_key": "env.BILLING_MCP_PRIVATE_KEY",
>           "key_id": "bifrost-2026-11"
>         }
>       }
>     ]
>   }
> }
> ```
>
> A client in config.json is set up when Bifrost starts. If Bifrost can't find the token endpoint within a few seconds, it skips that client and logs an error naming it; a client of the same name already saved keeps its saved settings.

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   mcp:
>     enabled: true
>     clientConfigs:
>       - name: "billing"
>         connectionType: "http"
>         httpConfig:
>           url: "https://mcp.billing.example.com/mcp"
>         authType: "client_credentials"
>         clientCredentials:
>           clientId: "env.BILLING_MCP_CLIENT_ID"
>           clientSecret: "env.BILLING_MCP_CLIENT_SECRET"
>           scopes: ["invoices:read"]
> ```
>
> The clientCredentials keys are the fields below in camelCase: privateKey, keyId, authMethod, signingAlgorithm, assertionAudience, tokenUrl, resource and audience.

## Setup (cont. 2)

| Field | Required | Description |
| - | - | - |
| client_credentials.client_id | Yes | Bifrost's client ID at the authorization server. Supports env. and vault. references. |
| client_credentials.client_secret | One of these two | The client's secret. Can't be combined with private_key. Supports env. and vault. references. |
| client_credentials.private_key | One of these two | PEM RSA or EC private key. Bifrost signs a client assertion with it for each token request, with the client ID as iss and sub. Register the matching public key with the authorization server. Can't be combined with client_secret. Supports env. and vault. references. |
| client_credentials.auth_method | No | How the secret is sent: client_secret_basic (HTTP Basic) or client_secret_post (request body). When empty, Bifrost uses the request body if the authorization server lists only client_secret_post, and HTTP Basic otherwise. Requires client_secret. |
| client_credentials.key_id | No | kid of the client assertion, for authorization servers that pick keys by ID. Requires private_key. |
| client_credentials.signing_algorithm | No | RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384 or ES512. When empty, Bifrost chooses from the key: the ES algorithm for an EC key's curve, and for an RSA key the first RSA algorithm the authorization server lists, otherwise RS256. With an env. or vault. private_key, Bifrost can't read the key when you save, so it uses RS256; set this field for an EC key, or when the authorization server doesn't accept RS256. Requires private_key. |
| client_credentials.assertion_audience | No | aud of the client assertion, for authorization servers that expect their issuer URL rather than the token endpoint (the default). Requires private_key. Must be an https URL; plain http is accepted only on localhost or a loopback address, for testing. |
