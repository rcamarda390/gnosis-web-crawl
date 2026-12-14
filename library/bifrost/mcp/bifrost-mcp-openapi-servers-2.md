---
title: "OpenAPI Servers: Base URL"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/openapi-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAPI Servers: Base URL."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-3.md
---

# OpenAPI Servers

> Source: https://docs.getbifrost.ai/mcp/openapi-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAPI Servers: Base URL.

## Base URL

The upstream defaults to the first servers entry of the document (server variables take their default value; relative URLs are resolved against the document's URL or 3.2 $self). Pick another server or type a custom base URL in the preview. A document with no absolute top-level server needs one, unless every operation (or its path) declares an absolute server of its own; each call then goes to its operation's server.

## Authentication

Two layers reach the API on every call:

1. Security schemes from the document. The preview lists every securitySchemes entry. For apiKey (header, query or cookie) and http bearer schemes you enter one value; for http basic a username and password. Values accept env.VAR and vault.path references. Stored credentials are encrypted only when encryption_key (or BIFROST_ENCRYPTION_KEY) is configured; without a key they are stored in plain text. The first security requirement of an operation whose schemes all have a credential is applied.
2. The server's own auth type. none, headers (static headers sent with every request) and per_user_headers (each caller supplies their own values) work as for any other server. [AWS SigV4](by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4.md) (aws_sigv4) signs every request to the API with Bifrost's AWS identity, for an API Gateway API that uses IAM authorization. OAuth and token exchange do not apply: there is no MCP server to run that handshake against. For the same reason a caller's per-user headers are saved once every required key has a value, with no verification handshake; the upstream API sees them on the first tool call.

## Per-user credentials for security schemes

With Auth Scope: Per-user, each security scheme sent in a header takes a header name instead of a stored value, and each caller supplies that header:

| Scheme | Default header | What the caller supplies |
| - | - | - |
| apiKey in a header | the scheme's own header name (for example api_key) | the key |
| http bearer | Authorization | Bearer <token> |
| http basic | Authorization | Basic <base64 of user:password> |

The header is forwarded to the API under that name, unchanged, and is added to the server's per_user_header_keys (Required Headers) for you. Rename it only if the API also accepts the credential under another header; clear it to keep a stored value for that scheme instead. apiKey schemes sent in the query or a cookie cannot come from a header, so they keep a stored value. When an operation requires a header scheme and a query or cookie scheme together, the caller's header counts for its scheme and the stored value of the other is still sent. Over the API, list the header in per_user_header_keys and leave that scheme out of security_credentials: a stored credential for a scheme whose header is in per_user_header_keys would replace every caller's own value, so create and update refuse it with 400.
