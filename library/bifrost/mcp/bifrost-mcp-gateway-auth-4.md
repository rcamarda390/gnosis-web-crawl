---
title: "Gateway Authentication: Configuration (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-5.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "mcp_server_auth_mode": "oauth",
>     "oauth2_server_config": {
>       "issuer_url": "https://bifrost.example.com",
>       "auth_code_ttl": 300,
>       "access_token_ttl": 600,
>       "disable_vk_identity": false
>     }
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | mcp_server_auth_mode | string | No | headers (default), both, or oauth. |
> | oauth2_server_config.issuer_url | string | Yes, when mode is both or oauth | Stable public URL advertised as the issuer in discovery docs and the JWT iss claim. A trailing slash is ignored. Supports env.MY_VAR syntax. Behind a path prefix (server.base_path) it must include the prefix, for example https://bifrost.example.com/bifrost; clients then fetch the discovery documents at the host root (https://bifrost.example.com/.well-known/oauth-authorization-server/bifrost, per RFC 8414 and RFC 9728), so the proxy must forward /.well-known/ to Bifrost as well. See [Serving under a path prefix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md). |
> | oauth2_server_config.browser_base_url | string | No | Where users' browsers reach Bifrost to sign in and approve access, when MCP clients reach it on a hostname browsers can't resolve. Unset, browsers use issuer_url. Include server.base_path when Bifrost is mounted under one. Supports env.MY_VAR syntax. API changes require dashboard authentication. See MCP clients and browsers on different hostnames. |
> | oauth2_server_config.allowed_redirect_uris | string\[] | No | Exact approved remote callback URIs. Remote callbacks are denied unless listed. Loopback callbacks and cursor://anysphere.cursor-mcp remain available without entries. A bare "*" entry allows any https callback; partial wildcards are rejected. API changes require dashboard authentication. |

## Configuration (cont. 2)

> | oauth2_server_config.auth_code_ttl | integer | No | Authorization code lifetime in seconds (default 300, max 900 = 15 minutes). |
> | oauth2_server_config.access_token_ttl | integer | No | Issued JWT lifetime in seconds (default 600). |
> | oauth2_server_config.disable_vk_identity | boolean | No | Require identity-provider login: removes the virtual-key option from consent and cuts off existing vk-mode grants (see Token Lifetime & Revocation). Only honored when an identity provider is configured, and only valid when mcp_server_auth_mode is oauth (400 otherwise). |

> [!NOTE]
>
> oauth2_server_config only applies when mcp_server_auth_mode is both or oauth. The RSA signing key used for JWTs is generated automatically the first time it's needed — no setup required. It is persisted to the database, so it survives restarts and is shared across all replicas; previously issued tokens stay valid after a restart.

> [!WARNING]
>
> issuer_url is required whenever mcp_server_auth_mode is both or oauth, for single-host deployments too: saving a config that turns on discovery without one is rejected. Left to a per-request fallback, the issuer identity would be derived from the unauthenticated request Host header on the always-public /.well-known/ endpoints, so the issuer, token_endpoint, and jwks_uri that MCP clients trust would depend on whatever Host value a request carried.
