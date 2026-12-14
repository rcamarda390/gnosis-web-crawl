---
title: "Per-Caller Discovery: Turn it on (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/per-caller-discovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-Caller Discovery: Turn it on (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-3.md
---

# Per-Caller Discovery

> Source: https://docs.getbifrost.ai/mcp/per-caller-discovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-Caller Discovery: Turn it on (cont. 1).

## Turn it on (cont. 1)

> [tab] API
>
> Set per_user_discovery when creating the server:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "acme_api",
>     "connection_type": "http",
>     "connection_string": "https://api.acme.example.com/mcp",
>     "auth_type": "per_user_headers",
>     "per_user_header_keys": ["X-API-Key"],
>     "user_headers": {
>       "X-API-Key": "your-admin-sample-key"
>     },
>     "per_user_discovery": true,
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> ```json theme={null}
> {
>   "status": "success",
>   "message": "MCP client registered and verified. Each user will submit their own headers and discover their own tools on first tool use."
> }
> ```
>
> The sample values in user_headers only verify the connection. They are not kept.
>
> To turn it on or off for an existing server, send only the field. Fields left out of the body keep their values:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{ "per_user_discovery": true }'
> ```
>
> A server whose auth type is not a per-user one, or whose connection type is openapi, is refused with 400.

## Turn it on (cont. 2)

> [tab] config.json
>
> Add per_user_discovery to the server's entry under mcp.client_configs:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "notion",
>         "connection_type": "http",
>         "connection_string": "https://mcp.notion.com/mcp",
>         "auth_type": "per_user_oauth",
>         "oauth_config": {
>           "client_id": "your-client-id",
>           "scopes": ["read"]
>         },
>         "per_user_discovery": true,
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | per_user_discovery | boolean | No | true discovers each caller's tools with their own credential. Only for per_user_oauth, per_user_headers and token_exchange, and not for connection_type openapi. Default false. |
>
> An entry whose per_user_discovery does not fit its auth or connection type is skipped at startup with an error in the log. A stored server of that name keeps its current configuration. Changing the value in the file later has the same effect as changing it in the UI (see Turning it on or off).
>
> The Helm chart takes the same setting as perUserDiscovery on an entry of bifrost.mcp.clientConfigs.

## Verification

Each per-user auth type keeps its one-time admin step. With Per-Caller Discovery on, the step only checks that the server works with its configuration, and nothing from it is kept:

* Per-User OAuth: the admin signs in once. Bifrost checks the sign-in, then deletes it.
* Per-User Headers: the admin's sample header values verify the connection and are not stored.
* Token Exchange: Bifrost exchanges the admin's identity token to verify the server, then keeps nothing.

Until the step completes, the server is pending_verification and serves no caller, not even its connect tool. A config.json-declared server starts there, and is verified from its view sheet as for any other per-user server.

Once the server is verified, it has no admin credential to repair. POST /api/mcp/client/{id}/reauthorize, and a repeat verify-headers or verify-exchange call, return 400. For a Per-User OAuth server, POST /api/mcp/client/{id}/reregister still works: it registers a new OAuth client with the provider, every caller signs in again, and the admin's sign-in afterwards only verifies the new registration.
