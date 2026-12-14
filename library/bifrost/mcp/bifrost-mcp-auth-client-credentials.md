---
title: "OAuth Client Credentials"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/client-credentials.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth Client Credentials."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials-2.md
---

# OAuth Client Credentials

> Source: https://docs.getbifrost.ai/mcp/auth/client-credentials.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth Client Credentials.

> Connect to MCP servers that issue tokens to machines, with credentials registered at their authorization server and one token shared by every caller.

## Overview

Some MCP servers are built for machine-to-machine use: no person signs in, and the server expects a client that holds its own credentials. The OAuth Client Credentials auth type (client_credentials) covers them. You register Bifrost as a client at the server's authorization server, give Bifrost that client ID and a secret or private key, and Bifrost obtains an access token itself.

It follows the [MCP OAuth Client Credentials extension](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), and Bifrost declares that extension to the server when it connects.

* One token per server. Every caller reaches the server with the same token, like [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) set up by an admin, but with no sign-in and no browser step.
* Secret or private key. Bifrost authenticates with a client secret, or signs a client assertion with a private key (private_key_jwt) so no shared secret leaves your deployment.
* Checked when you save. Bifrost requests a token while saving, so credentials the authorization server refuses are reported straight away rather than on the first tool call.

| | OAuth 2.0 (oauth) | Client Credentials (client_credentials) |
| - | - | - |
| Who signs in | An admin, once, in a browser | Nobody |
| Client registration | Bifrost can register itself, or you enter a client | You register the client in advance |
| How Bifrost authenticates | Client secret, or none for a public client | Client secret or private key |
| Token renewal | Refresh token | A new token request with the same credentials |

## Prerequisites

* A client for Bifrost at the server's authorization server, allowed to use the client_credentials grant. How you register one depends on the service.
* Its credential: a client secret, or a private key whose public key you register with the authorization server. The key is an RSA or EC key in PEM form.
* The MCP server is reachable over HTTP or SSE. STDIO and OpenAPI servers can't use this auth type.

## Setup

> [tab] Web UI
>
> 1. Go to MCP Registry and click New MCP Server.
> 2. Enter the server's name and URL, then choose OAuth Client Credentials as the Authentication type.
> 3. Under Client Credentials Configuration, enter the Client ID.
> 4. Under Authenticate with, choose:
>    * Client secret, then enter the Client secret. Leave Send the secret on Automatic unless the server accepts only one method.
>    * Private key (private\_key\_jwt), then paste the Private key. Leave Signing algorithm on Automatic (from the key) unless the server needs a specific one. For a key entered as an env. or vault. reference, choose the algorithm yourself (see the table below).
> 5. Leave Token URL empty to have Bifrost find it, or enter the server's token endpoint.
> 6. Add Scopes if the server needs them, and an Audience for authorization servers that ask for one, such as Auth0 (see Settings for common authorization servers). Then click Create.
>
>    OAuth Client Credentials configuration in the New MCP Server form
>
> To change the credentials later, open the server's Edit sheet and go to the Authentication tab.
