---
title: "OAuth 2.0 Authentication: Client name, website and logo (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Client name, website and logo (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-5.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-7.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Client name, website and logo (cont. 1).

## Client name, website and logo (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "mcp_oauth_client_name": "Acme AI Gateway",
>     "mcp_oauth_client_uri": "https://acme.example.com",
>     "mcp_oauth_logo_uri": "https://acme.example.com/logo.png"
>   }
> }
> ```

* The name can be up to 255 bytes and cannot contain control characters.
* The website and logo must be HTTPS URLs of up to 512 bytes, without a username, password or fragment (#...).
* The upstream server loads the logo itself, so host it somewhere that server can reach.

A change does not reach every server at once:

* Servers using the client metadata document pick it up the next time they read the document. They may cache it, so this can take a while.
* A document you host yourself has to be published again, since your copy still carries the old values.
* Servers Bifrost registered with through Dynamic Client Registration keep the name they were given at registration. Use Reauthorize with a new client to register again with the new values.
* Servers with a client ID you entered by hand show whatever you set when you registered that client with them.

## OAuth discovery

If only client_id and server_url are provided, Bifrost will probe in order:

1. <server_url>/.well-known/oauth-authorization-server (RFC 8414)
2. <server_url>/.well-known/openid-configuration
3. MCP server metadata returned by the server itself

```json theme={null}
{
  "oauth_config": {
    "client_id":  "your-client-id",
    "server_url": "https://api.example.com",
    "scopes":     ["mcp:read"]
  }
}
```

Bifrost only uses an authorization server's metadata when the issuer it names is exactly the authorization server it was fetched for. A provider whose metadata names a different issuer, even one that differs only by a trailing slash, fails discovery. Ask the provider to correct its metadata. Entering its endpoints by hand also works, but then Bifrost has no issuer to check sign-in responses against, so it cannot confirm they come from that authorization server.

## Authorization server changes

Bifrost remembers which authorization server issued an MCP client's OAuth credentials, and checks that the MCP server still points to it each time a sign-in or reauthorization starts. The check needs the MCP server's authorization metadata: if Bifrost cannot read it, the sign-in goes ahead with the stored authorization server. An MCP client set up before this check existed is tied to its authorization server once the token URL it uses matches the one the MCP server names. If the MCP server has moved to a different authorization server:

* Client ID Metadata Document: Bifrost's client ID carries over when the new authorization server supports Client ID Metadata Documents. Otherwise Bifrost falls back to Dynamic Client Registration with it.
* Dynamic Client Registration: Bifrost registers a new client with the new authorization server. If the new server offers no registration, or registration fails, the sign-in fails; register a client with it yourself and enter its credentials as below.
* Credentials entered by hand: the sign-in fails with an error naming both authorization servers. Register a client with the new one, set its client_id / client_secret on the MCP client (and its authorize_url / token_url, if they differ from the old server's), then reauthorize. The reauthorization binds the MCP client to the new authorization server.

The move happens when the sign-in starts. Once the MCP client has moved to the new authorization server, every credential bound to it is signed out, including every end user's on a per_user_oauth server, since Bifrost cannot use tokens from the old authorization server with the new one. Bifrost does not revoke them at the old authorization server. They stay signed out even if that sign-in is then abandoned or denied. A move that fails, such as one with credentials entered by hand for the old server, signs nobody out.
