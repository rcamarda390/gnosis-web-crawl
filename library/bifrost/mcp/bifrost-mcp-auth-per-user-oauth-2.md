---
title: "Per-User OAuth: Setup (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User OAuth: Setup (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-3.md
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User OAuth: Setup (cont. 1).

## Setup (cont. 1)

> [tab] config.json
>
> Declare the client with an inline oauth_config block:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "notion",
>         "connection_type": "http",
>         "connection_string": "https://mcp.notion.so/sse",
>         "auth_type": "per_user_oauth",
>         "oauth_config": {
>           "client_id": "your-client-id",
>           "scopes": ["read_user", "read_database"]
>         },
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```
>
> The oauth_config block itself is optional, and every inner field is optional. authorize_url / token_url come from RFC 8414 discovery off connection_string when the upstream supports it, and client_id / client_secret can be obtained via RFC 7591 Dynamic Client Registration. The minimum viable declaration is { "auth_type": "per_user_oauth", "connection_string": "..." }. Each user's sign-in also checks that the MCP server still points to the authorization server its credentials came from; see [Authorization server changes](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md).
>
> > [!NOTE]
> >
> > client_id and client_secret support env.VAR_NAME and vault.path references — "client_secret": "env.GITHUB_SECRET" resolves from the environment at runtime, and the reference (not the resolved secret) is what gets stored. Plain values also work (encrypted at rest, redacted in API responses). The other fields (authorize_url, token_url, registration_url, scopes) take literal values only.
>
> At boot the client lands in pending_verification state. From the MCP Gateway UI, open the client and click Verify — Bifrost runs the same admin test login popup the Web UI flow uses. On success the client transitions to healthy with the tool list discovered, and the admin's bootstrap token is retained as the admin discovery credential for later tool-list refresh.
>

## Setup (cont. 2)

> The same flow is scriptable: POST /api/mcp/client/{id}/initiate-verification ({id} = MCP client ID) returns authorize_url plus status_url / complete_url hints — open authorize_url in a browser for the one-time admin login, poll status_url until authorized, then POST complete_url to run verification and tool discovery.
>
> Lifecycle across restarts and config edits: the verified state (oauth_config_id + discovered tools) is server-side and survives restarts and config.json re-syncs. Mutable fields (tool lists, headers, pricing, etc.) can be edited freely in config.json. Immutable fields (auth_type, connection_type, connection_string, stdio_config) cannot be changed after creation: file edits to them are ignored, matching the update API, and Bifrost logs a warning naming the ignored fields at the next boot. To change any of them, delete the client, update the block, and restart (the recreated client re-enters pending_verification). The oauth_config block is different: editing it on an already-verified client rotates the stored OAuth credentials in place and flips every bound token (end-user tokens and the admin discovery credential alike) to needs_reauth, with a boot warning that existing sessions must re-authenticate. The same rotation is available over the API via PUT /api/mcp/client/{id} with an oauth_config body; see [Rotation on the OAuth 2.0 page](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) for the full field-preservation semantics.

> [!NOTE]
>
> If the upstream server supports OAuth Discovery (RFC 8414), you can leave the authorize and token URLs blank and provide only the Connection URL plus client ID. Bifrost discovers the endpoints automatically.

## Setup (cont. 3)

> [!TIP]
>
> Providers that only issue refresh tokens on explicit request (Google needs access_type=offline&prompt=consent) will otherwise hand out access-token-only grants that expire within about an hour and flip to needs_reauth. Append the provider's offline-access parameters to authorize_url; Bifrost preserves query parameters already present on it. See the [refresh-token warning on the OAuth 2.0 page](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md).
