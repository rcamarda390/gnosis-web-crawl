---
title: "Schema Reference: mcp (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: mcp (cont. 3)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-12.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: mcp (cont. 3).

## mcp (cont. 3)

| Field | Type | Description |
| - | - | - |
| tls_config | object | { "insecure_skip_verify": bool, "ca_cert_pem": string } — skip TLS verification (development only) and/or trust a custom CA certificate for this client's connection. ca_cert_pem supports env.VAR_NAME. |

Auth-type-specific fields:

| Field | Auth type | Description |
| - | - | - |
| oauth_config | oauth, per_user_oauth | Optional inline OAuth provider block. The whole block can be omitted, and any inner field (client_id, client_secret, authorize_url, token_url, registration_url, scopes) can be omitted individually — RFC 8414 metadata discovery + RFC 7591 dynamic client registration fill the gaps off connection_string at admin-click time. client_id / client_secret support env.VAR_NAME and vault.path references (resolved at runtime, reference stored); the other fields take literal values (encrypted at rest, redacted in API responses). |
| per_user_header_keys | per_user_headers | Required, non-empty. Array of header names each end-user must supply. |
| token_exchange | token_exchange | Required. { "audience": string, "use_idp_credentials": boolean (optional, default false), "client_id": SecretVar (required unless use_idp_credentials is true), "client_secret": SecretVar (optional, public clients; ignored when use_idp_credentials is true), "scopes": string[] (optional), "authorization_server_url": string (optional) }. client_id/client_secret support env.VAR_NAME/vault.path references. use_idp_credentials performs the exchange as the SSO login application instead of a dedicated one — required for Microsoft Entra ID, see [Token Exchange auth](https://docs.getbifrost.ai/mcp/auth/token-exchange.md#prerequisites). Include "offline_access" in scopes where the identity provider supports it to keep the retained admin discovery credential self-renewing instead of expiring into needs_reauth. |

## mcp (cont. 4)

The per-user auth types (per_user_oauth, per_user_headers, token_exchange) need connection_type "http", because each call opens its own connection. On "sse" or "stdio" the schema rejects them and Bifrost skips the client at boot with an error naming it; a client already stored under that name keeps its stored configuration. An omitted auth_type is "headers".

The schema enforces these pairings: oauth_config is rejected on non-OAuth auth types, per_user_header_keys is rejected on any auth type other than per_user_headers, and token_exchange is rejected on any auth type other than token_exchange — a misplaced block fails $schema validation instead of being silently ignored.

> [!WARNING]
>
> Enterprise only: auth_type: "token_exchange" in config.json is rejected on OSS — the client is skipped entirely at boot with an error logged naming it. Declare token_exchange clients via the API/Web UI on an enterprise deployment instead if you need them in a non-enterprise config.json environment during a migration.

> [!WARNING]
>
> Migration note: oauth_config_id is no longer a valid field on MCP client entries in config.json. Older guidance for shared OAuth suggested checking it in after completing an OAuth flow — remove it from existing config files (declare an oauth_config block instead, or leave the client to the dashboard). Bifrost now ignores the field if present (with a warning at boot): the OAuth link is managed server-side and survives restarts and config re-syncs on its own, and $schema-based editor/CI validation rejects the field.
