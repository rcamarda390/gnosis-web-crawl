---
title: "Migrating to v2.0.0: Pagination changes"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v2.0.0: Pagination changes."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0-3.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0-5.md
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v2.0.0: Pagination changes.

## Pagination changes

Canonical Team and User list APIs use limit and zero-based offset, and return count, total_count, limit, and offset. Legacy aliases continue accepting page and preserve their former response envelopes during the compatibility window.

```http theme={null}
GET /api/governance/teams?limit=20&offset=40
GET /api/governance/users?limit=20&offset=40
```

Audit logs are unchanged: /api/governance/audit-logs keeps the one-based page and limit parameters and the response envelope it served on /api/audit-logs. Only the path moved.

## Team customer semantics

The canonical Team customer_id field retains the Open Source budget-hierarchy meaning. Enterprise many-to-many customer attachments use the relationship endpoints under /api/governance/teams/{team_id}/customers. Do not use the scalar customer_id field to represent Enterprise many-to-many membership.

## Breaking Change 4: HTTPTransportPreHook Now Runs After Authentication

What changed: the plugin HTTP transport pipeline gained a phase. HTTPTransportPreAuthHook now runs *before* the transport's authentication middlewares, and HTTPTransportPreHook — which used to hold that position — runs *after* them.

```
before:  HTTPTransportPreHook → auth → handler
after:   HTTPTransportPreAuthHook → auth → HTTPTransportPreHook → handler
```

Who is affected: any custom plugin that writes a credential from HTTPTransportPreHook — a virtual key on x-bf-vk, an Authorization header, an x-api-key — typically to derive one from an upstream identity header.

> [!WARNING]
>
> Whether this breaks the plugin depends on what authenticates inference in your deployment, and neither outcome reports an error.
>
> * Authentication rejects the request — Enterprise with an identity provider configured and enforce_auth_on_inference enabled. Authentication runs first, so HTTPTransportPreHook never executes and the credential is never written.
> * Authentication permits the request — every Open Source deployment, because inference auth is a deliberate pass-through, and Enterprise without an identity provider. The hook still runs, and the header it writes is still visible to components downstream of it, so governance validates the key and the plugin keeps working.
>
> The second case is why this can look deployment-specific: the same plugin binary keeps working on one gateway and stops on another. In both cases the credential is now written after the point that authenticates it, so move that work to HTTPTransportPreAuthHook — the only phase where a credential is guaranteed to be in place before authentication reads it.

How to fix it: rename the function. HTTPTransportPreAuthHook receives the same *HTTPRequest — headers, query, path params and body — and applies the same mutations, so nothing inside the hook body changes.

Before (v1.x — credential injected from the pre-hook):
