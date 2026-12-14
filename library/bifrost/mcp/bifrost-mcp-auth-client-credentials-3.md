---
title: "OAuth Client Credentials: Setup (cont. 3)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/client-credentials.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth Client Credentials: Setup (cont. 3)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials-4.md
---

# OAuth Client Credentials

> Source: https://docs.getbifrost.ai/mcp/auth/client-credentials.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth Client Credentials: Setup (cont. 3).

## Setup (cont. 3)

| Field | Required | Description |
| - | - | - |
| client_credentials.token_url | No | The token endpoint, as an https URL. When empty, Bifrost finds it from the MCP server, as described below. |
| client_credentials.scopes | No | Scopes to request. |
| client_credentials.resource | No | Resource indicator sent with the token request. Left out, Bifrost sends the MCP server's URL. Set it to "" for an authorization server that refuses the parameter; in the Web UI, turn on Don't send a resource. |
| client_credentials.audience | No | audience sent with the token request, for authorization servers that pick the API from it instead of from the resource, such as Auth0. Left out, it isn't sent. |

## How Bifrost gets the token

When you save, Bifrost settles everything it needs so later token requests depend only on what you saved:

1. Token endpoint. With Token URL empty, Bifrost asks the MCP server where its authorization server is and reads that server's metadata. The metadata must list the client_credentials grant. If it doesn't, or doesn't say, set Token URL yourself to use the endpoint anyway.
2. Sending the secret, or signing the assertion. Bifrost picks Automatic choices as described in the table above, and checks your choices against what the authorization server lists, when it lists them.
3. A first token. Bifrost requests one token. If the authorization server refuses the credentials, the save fails with its reason.

The token URL, send method and signing algorithm Bifrost chose are saved with the server and shown in its details.

On tool calls, Bifrost reuses the token for every caller until shortly before it expires, then requests a new one with the same credentials. There is no refresh token and nothing for a person to renew. If the MCP server rejects the token before then, Bifrost requests a new one and connects again.

### Changing the credentials

Editing the client ID, secret, key, scopes, resource or audience takes effect on the next token request. Changing Token URL or Assertion audience changes where your credential is sent, so Bifrost asks you to enter the secret or private key again before it saves. A credential kept as an env. or vault. reference is sent as the reference and doesn't need re-entering.

## Settings for common authorization servers

Authorization servers differ in what they expect on a token request. These are the settings that differ from the defaults.

### Auth0

Auth0 picks the API a token is for from its own audience parameter. It reads the resource instead only when the tenant's Resource Parameter Compatibility Profile is on, and the resource must then be the API's Identifier, not the MCP server URL Bifrost sends by default.

* Token URL: https://<your-tenant>.auth0.com/oauth/token, or your custom domain.
* Audience: the Identifier of the API, under Applications > APIs in the Auth0 dashboard.
* Authorize Bifrost's Machine to Machine application for that API, with the scopes it requests.

Without an audience, Auth0 refuses the request with "No audience parameter was provided, and no default audience has been configured", unless the tenant has a Default Audience set under Settings > API Authorization Settings, or has the compatibility profile on and Resource is set to the API's Identifier.

### Microsoft Entra ID

* Token URL: https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/token. Entra's metadata doesn't list its grants, so Bifrost can't find it on its own.
* Scopes: one scope, the Application ID URI followed by /.default, for example api://mcp-server/.default.
* Turn on Don't send a resource ("resource": ""); Entra refuses the parameter.
* Use a client secret. Entra expects a certificate thumbprint in the client assertion, which Bifrost's private key assertion doesn't carry.

### Okta

With a custom authorization server, Bifrost can find the token endpoint on its own. Request at least one scope unless the authorization server has a default scope; otherwise Okta refuses the request with invalid_scope.
