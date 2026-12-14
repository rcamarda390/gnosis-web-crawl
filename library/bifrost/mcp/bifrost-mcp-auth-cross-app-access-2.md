---
title: "Cross App Access (ID-JAG): Setup"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cross App Access (ID-JAG): Setup."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access-3.md
---

# Cross App Access (ID-JAG)

> Source: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cross App Access (ID-JAG): Setup.

## Setup

> [tab] Web UI
>
> 1. Add the MCP server and choose Token exchange as the auth type.
> 2. Under How the upstream token is obtained, choose Cross App Access (ID-JAG).
> 3. Set Audience to the issuer of the service's authorization server, as configured in Okta's resource connection.
> 4. Enter Client ID at the upstream server, and its secret if the client is confidential.
> 5. Save, then verify the client as yourself. Bifrost runs both exchanges with your own SSO session and discovers the server's tools.

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "linear",
>         "connection_type": "http",
>         "connection_string": "https://mcp.linear.app/mcp",
>         "auth_type": "token_exchange",
>         "token_exchange": {
>           "profile": "id_jag",
>           "audience": "https://mcp.linear.app",
>           "scopes": ["read"],
>           "resource_client_id": "env.LINEAR_XAA_CLIENT_ID",
>           "resource_client_secret": "env.LINEAR_XAA_CLIENT_SECRET"
>         }
>       }
>     ]
>   }
> }
> ```

> [!NOTE]
>
> The example uses Linear, which needs its own setup before it accepts ID-JAGs from Okta. In Linear, configure SAML through Okta's app catalog (OIN), turn on MCP enterprise managed authentication at the bottom of the Okta identity provider settings, and paste your Okta org's issuer, for example https://your-org.okta.com. See [Linear's MCP docs](https://linear.app/docs/mcp).

## Setup (cont. 1)

| Field | Required | Description |
| - | - | - |
| token_exchange.profile | Yes | id_jag. |
| token_exchange.audience | Yes | Issuer of the upstream authorization server. Okta writes it into the ID-JAG's aud. |
| token_exchange.scopes | No | Scopes to request; Okta grants at most what the resource connection allows. |
| token_exchange.resource_client_id | Yes | Bifrost's client ID at the upstream authorization server. Supports env. and vault. references. |
| token_exchange.resource_client_secret | No | Secret for that client; omit for a public client or when using a private key. Sent as resource_client_auth_method says. |
| token_exchange.resource_client_auth_method | No | How the secret is sent: client_secret_basic (HTTP Basic) or client_secret_post (request body). When empty, Bifrost uses the request body if the server's metadata lists only client_secret_post, and HTTP Basic otherwise. With resource_token_endpoint set no metadata is read, so set this when the server accepts only the request body. Requires resource_client_secret. |
| token_exchange.resource_private_key | No | PEM RSA or EC private key. When set, Bifrost authenticates to the upstream authorization server with private_key_jwt instead of a secret: it signs a client assertion whose iss and sub are resource_client_id and whose aud is the upstream token endpoint, or resource_assertion_audience when set. Register the matching public key with the upstream server. Can't be combined with resource_client_secret. Supports env. and vault. references. |
| token_exchange.resource_key_id | No | kid header of the client assertion, when the upstream server selects keys by ID. Requires resource_private_key. |
| token_exchange.resource_signing_algorithm | No | RS256 (default), RS384, RS512, PS256, PS384, PS512, ES256, ES384 or ES512. Use an ES algorithm with an EC key whose curve matches it (P-256 for ES256). Requires resource_private_key. |
