---
title: "Per-User Headers: Setup (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User Headers: Setup (cont. 2)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-4.md
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User Headers: Setup (cont. 2).

## Setup (cont. 2)

> [tab] config.json
>
> Declare the client with auth_type: "per_user_headers" and the required header-name schema. The admin's sample values aren't included in config.json — they're collected by the UI when verification runs.
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "acme_api",
>         "connection_type": "http",
>         "connection_string": "https://api.acme.example.com/mcp",
>         "auth_type": "per_user_headers",
>         "per_user_header_keys": ["X-API-Key", "X-Tenant-ID"],
>         "headers": {
>           "X-Region": "us-east-1"
>         },
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```
>
> At boot the client lands in pending_verification state. From the MCP Gateway UI, open the client and click Verify — Bifrost opens the same sample-values dialog the Web UI Create flow uses. Submit values, the upstream verify runs, tools are discovered, the values are retained as the admin discovery credential for later tool-list refresh, and the client transitions to healthy.
>
> The same step is scriptable — no browser involved:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client/{id}/verify-headers \
>   -H "Content-Type: application/json" \
>   -d '{
>     "user_headers": {
>       "X-API-Key": "sample-admin-key",
>       "X-Tenant-ID": "verification-tenant"
>     }
>   }'
> ```
>
> user_headers must cover every declared key. On success the response carries tools_count and the client transitions to healthy; a 422 means the upstream verify failed (retry with different values). The endpoint can be called again at any time: each call re-runs the upstream verify with the values sent and, on success, replaces the stored admin discovery credential, which is how a credential in needs_update is repaired.
>

## Setup (cont. 3)

> Lifecycle across restarts and config edits: the verified state (discovered tools) is server-side and survives restarts and config.json re-syncs, including edits to per_user_header_keys — new keys apply to end-user submissions without re-verification. The key list cannot be *emptied*, though: an edit that removes all keys is ignored and the stored keys kept (with a warning at boot). Immutable fields — auth_type, connection_type, connection_string, stdio_config — cannot be changed after creation: file edits to them are ignored with a boot warning, matching the update API. Delete the client and re-declare it to change them.

## Static admin headers

per_user_headers clients can carry both:

* Per-user values — what each end-user submits (e.g., X-API-Key, X-Tenant-ID)
* Static admin headers — what the admin sets once and is sent on every per-user request (e.g., X-Region, X-Tenant-Class)

There is a strict separation between the two:

1. Static admin headers are not allowed to override per-user header names. If X-API-Key appears in both per_user_header_keys and headers, the static value is dropped on the wire — the per-user value wins.
2. Authorization is treated as a credential by Bifrost and is never exposed to connect-plugins or accidentally leaked.
3. Static admin headers are visible to connect-plugins (so a plugin can read e.g. X-Region and mutate it); per-user values aren't.
