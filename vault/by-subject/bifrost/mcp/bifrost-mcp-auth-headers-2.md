---
title: "Header-Based Authentication: Header lifecycle"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Header-Based Authentication: Header lifecycle."
relates_to: ["bifrost-mcp-auth-headers"]
---

# Header-Based Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Header-Based Authentication: Header lifecycle.

## Header lifecycle

* **At connect time**, Bifrost opens a persistent transport with these headers attached. The same transport is reused for every tool call.
* **`Authorization`** is treated specially — even if you set it via `headers`, the credential-store layer overrides it with the OAuth bearer for `auth_type=oauth` clients. For `headers` clients there is no override, so the literal value goes through.
* **Editing** headers on an existing MCP client triggers a connection reset so the new headers take effect immediately. The MCP client's `connection_type`, `auth_type`, and `connection_string` are immutable after creation.

***

## Combining with `per_user_headers`

`per_user_headers` clients support a **static admin headers** section in addition to the per-user values. Use it for tenant headers or any constant that should accompany every per-user request. See [Per-User Headers — Static admin headers](./per-user-headers#static-admin-headers).

***

## Next Steps

* [OAuth 2.0](./oauth) — when the upstream provides OAuth and you want token refresh
* [Per-User Headers](./per-user-headers) — when each user has their own key
* [Connecting to MCP Servers](../connecting-to-servers) — connection-type details

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
