---
title: "OAuth Client Credentials: Authorization servers on a private network"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/client-credentials.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth Client Credentials: Authorization servers on a private network."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials-3.md
---

# OAuth Client Credentials

> Source: https://docs.getbifrost.ai/mcp/auth/client-credentials.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth Client Credentials: Authorization servers on a private network.

## Authorization servers on a private network

Like [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md), Bifrost sends token requests and discovery only to public addresses by default. If the authorization server or the MCP server runs on the same host or inside your network, add its host, IP address or CIDR range to the OAuth Private Network Allowlist in MCP Settings.

## Troubleshooting

### "does not advertise the client\_credentials grant"

The authorization server's metadata doesn't list the client_credentials grant, so Bifrost won't assume it is accepted. If you know the server accepts it, set Token URL to its token endpoint and save again.

### "could not discover the token endpoint"

Bifrost couldn't find the authorization server from the MCP server, or couldn't read its metadata. Check the server URL, then set Token URL yourself. For a server on a private network, see Authorization servers on a private network.

### "the token endpoint refused the client credentials"

The authorization server rejected the token request; its reason follows in the message. Check the client ID and secret, that the client may use the client_credentials grant, and that the requested scopes are allowed. With a private key, check that the registered public key matches it and that Key ID is the one the server registered.

### "No audience parameter was provided"

The authorization server is Auth0, and it needs the API the token is for. Set Audience to the API's Identifier; see Auth0.

### "the authorization server does not accept ..."

The authorization server lists the ways it accepts client authentication or the signing algorithms it accepts, and your choice isn't one of them. The message names what it accepts: pick one of those under Send the secret or Signing algorithm, or switch between a secret and a private key.

### "Re-enter it" when saving an edit

Token URL or Assertion audience changed, so the saved secret or private key isn't sent to the new target until you enter it again.

## Next Steps

* [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) - Shared OAuth with an admin sign-in, for servers that need a person's authorization
* [Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md) - Each caller reaches the server under their own identity
* [Connections, States & Lifecycles](by-subject/bifrost/mcp/bifrost-mcp-connections.md) - How shared clients connect and recover
