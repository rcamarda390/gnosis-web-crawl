---
title: "Schema Reference: mcp (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Schema Reference: mcp (cont. 3)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-12.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Schema Reference: mcp (cont. 3).

## mcp (cont. 3)

| Field | Type | Description |
| - | - | - |
| tls_config | object | { "insecure_skip_verify": bool, "ca_cert_pem": string } — skip TLS verification (development only) and/or trust a custom CA certificate for this client's connection. ca_cert_pem supports env.VAR_NAME. |

Auth-type-specific fields:

| Field | Auth type | Description |
| - | - | - |
| oauth_config | oauth, per_user_oauth | Optional inline OAuth provider block. The whole block can be omitted, and any inner field (client_id, client_secret, authorize_url, token_url, registration_url, scopes) can be omitted individually — RFC 8414 metadata discovery + RFC 7591 dynamic client registration fill the gaps off connection_string at admin-click time. client_id / client_secret support env.VAR_NAME and vault.path references (resolved at runtime, reference stored); the other fields take literal values (encrypted at rest, redacted in API responses). |
| per_user_header_keys | per_user_headers | Required, non-empty. Array of header names each end-user must supply. |
| token_exchange | token_exchange | Required. { "audience": string, "use_idp_credentials": boolean (optional, default false), "client_id": SecretVar (required unless use_idp_credentials is true), "client_secret": SecretVar (optional, public clients; ignored when use_idp_credentials is true), "scopes": string[] (optional), "authorization_server_url": string (optional) }. client_id/client_secret support env.VAR_NAME/vault.path references. use_idp_credentials performs the exchange as the SSO login application instead of a dedicated one — required for Microsoft Entra ID, see [Token Exchange auth](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md). Include "offline_access" in scopes where the identity provider supports it to keep the retained admin discovery credential self-renewing instead of expiring into needs_reauth. |

## mcp (cont. 4)

| Field | Auth type | Description |
| - | - | - |
| client_credentials | client_credentials | Required. { "client_id": SecretVar, "client_secret": SecretVar or "private_key": SecretVar (one of the two), "token_url": string (optional, discovered when empty), "scopes": string[] (optional), "resource": string (optional) }, plus the private-key and send-method options. See [OAuth Client Credentials](by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials.md) for every field. |
| aws_sigv4 | aws_sigv4 | Required. { "region": SecretVar, "service": string (optional, default "bedrock-agentcore"), "role_arn": SecretVar (optional), "external_id": SecretVar (optional, needs role_arn), "session_name": SecretVar (optional, needs role_arn) }. Bifrost signs with the AWS identity it runs as. See [AWS SigV4](by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4.md) for every field. |

The per-user auth types (per_user_oauth, per_user_headers, token_exchange) need connection_type "http", because each call opens its own connection. On "sse" or "stdio" the schema rejects them and Bifrost skips the client at boot with an error naming it; a client already stored under that name keeps its stored configuration. client_credentials and aws_sigv4 authenticate HTTP requests, so they also work on "sse" but not "stdio"; aws_sigv4 additionally works on "openapi". An omitted auth_type is "headers".

The schema enforces these pairings: oauth_config is rejected on non-OAuth auth types, per_user_header_keys is rejected on any auth type other than per_user_headers, and token_exchange and aws_sigv4 are rejected on any auth type other than their own — a misplaced block fails $schema validation instead of being silently ignored.
