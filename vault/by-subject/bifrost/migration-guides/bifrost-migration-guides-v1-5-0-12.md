---
title: "Migrating to v1.5.0: Troubleshooting (cont. 1)"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v1.5.0: Troubleshooting (cont. 1)."
relates_to: ["bifrost-migration-guides-v1-5-0", "bifrost-migration-guides-v1-5-0-11"]
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v1.5.0: Troubleshooting (cont. 1).

## Troubleshooting (cont. 1)

**Virtual Key response missing `budgets` field**

If you are creating Virtual Keys via the API using the old singular `budget` field, it will be ignored. Use the new `budgets` array format instead. If the VK was migrated from v1.4.x, the automatic migration should have converted the existing budget. Check that the migration ran successfully on startup.

**Go SDK build error: `undefined: schemas.BifrostContextKeyDirectKey`**

The constant is removed in v1.5.0. Register the key on your `Account` implementation (or via `POST /api/providers/{provider}/keys` if you use the database-backed config store) and pin it per request with `BifrostContextKeyAPIKeyID` or `BifrostContextKeyAPIKeyName`. See [Breaking Change 14](#breaking-change-14-direct-key-bypass-removed-http-gateway-and-go-sdk) for a before/after example.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
