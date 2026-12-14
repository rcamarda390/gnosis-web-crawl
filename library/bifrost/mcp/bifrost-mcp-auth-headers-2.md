---
title: "Header-Based Authentication: Header lifecycle"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Header-Based Authentication: Header lifecycle."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md
---

# Header-Based Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Header-Based Authentication: Header lifecycle.

## Header lifecycle

* At connect time, Bifrost opens a persistent transport with these headers attached. The same transport is reused for every tool call.
* Authorization is treated specially — even if you set it via headers, the credential-store layer overrides it with the OAuth bearer for auth_type=oauth clients. For headers clients there is no override, so the literal value goes through.
* Editing headers or tls_config on an existing, enabled HTTP or SSE client first tries the new values against the server. If the server rejects them, the edit answers 422 and nothing changes; otherwise the connection is reset so the new values take effect immediately. On a disabled client the edit is stored and used when the client is enabled again. The MCP client's connection_type, auth_type, and connection_string are immutable after creation.

## Combining with per_user_headers

per_user_headers clients support a static admin headers section in addition to the per-user values. Use it for tenant headers or any constant that should accompany every per-user request. See [Per-User Headers — Static admin headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md).

## Next Steps

* [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) — when the upstream provides OAuth and you want token refresh
* [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md) — when each user has their own key
* [Connecting to MCP Servers](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) — connection-type details
