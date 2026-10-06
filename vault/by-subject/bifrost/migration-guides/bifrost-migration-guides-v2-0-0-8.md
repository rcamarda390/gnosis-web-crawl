---
title: "Migrating to v2.0.0: Migration Checklist"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v2.0.0: Migration Checklist."
relates_to: ["bifrost-migration-guides-v2-0-0", "bifrost-migration-guides-v2-0-0-7"]
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v2.0.0: Migration Checklist.

## Migration Checklist

<Steps>
  <Step title="Check for internally-hosted custom plugins">
    Look at every entry in `config.json`'s `plugins` list (or the equivalent admin-API-managed plugin configs) for a `path` that is an `http://` or `https://` URL pointing at a private, loopback, or otherwise internal address.
  </Step>

  <Step title="Allowlist internal plugin hosts, or switch to a local file path">
    For any internal URL found above, add the host (or its CIDR) to `server.plugin_download_private_allowlist` in `config.json`, or mount the binary locally and use a file path instead.
  </Step>

  <Step title="Confirm dashboard auth is configured before creating a custom-path plugin">
    If dashboard auth is disabled or unconfigured, `POST /api/plugins` and `PUT /api/plugins/{name}` will now reject any request that sets a custom `path`. Enable dashboard authentication first if you need to register a plugin with a custom binary path.
  </Step>

  <Step title="Move credential work in custom plugins to `HTTPTransportPreAuthHook`">
    Grep your plugins for writes to `x-bf-vk`, `Authorization`, `x-api-key`, `x-goog-api-key`, or `api-key` inside `HTTPTransportPreHook`. Any you find must move to `HTTPTransportPreAuthHook` — the rename is the whole migration, and the failure mode if you miss one is silent.
  </Step>

  <Step title="Move governance API callers to canonical `/api/governance` paths">
    Update API clients, scripts, Postman collections, and UI callers using the [endpoint mapping](#endpoint-mapping). On Enterprise, upgrade so it installs its Team read handler before Open Source route registration.
  </Step>

  <Step title="Replace `page` with `offset` on canonical Team and User list requests">
    Canonical Team and User list endpoints use `limit` and zero-based `offset`. Audit logs are unchanged and keep one-based `page`.
  </Step>

## Migration Checklist (cont. 1)

  <Step title="Grant `VirtualKeys:View` where a user's virtual keys are read">
    Any role or API key that reads `/api/governance/users/{user_id}/virtual-keys` with only `Users` permission needs `VirtualKeys:View` added (see [Permissions](#permissions)).
  </Step>

  <Step title="Monitor deprecated-route telemetry until alias traffic reaches zero">
    Legacy governance paths remain executable aliases for one complete GA release and return a `Deprecation` header. They are planned for removal in the following major release.
  </Step>

  <Step title="Update consumers of the request cost object">
    Any client parsing `cost` / `token_usage.cost`, or Go code reading `schemas.BifrostCost`, must move from the flat fields (`input_tokens_cost`, `reasoning_tokens_cost`, ...) to the nested input/output/additional shape (see the [JSON field mapping](#json-field-mapping)).
  </Step>

  <Step title="Update custom log store implementations for the new BulkUpdateCost signature">
    If you implement `framework/logstore.LogStore`, change `BulkUpdateCost` to take `map[string]CostUpdate` and read each value's `Total`, `Input`, `Output`, and `Additional`. `CostUpdateFromBreakdown` belongs in the caller that builds the update map, not the implementation.
  </Step>

  <Step title="Migrate legacy observability attribute and custom-label keys">
    Update dashboards, alerts, collector processors, recording rules, and Go integrations to use the [canonical observability keys](#breaking-change-6-legacy-observability-attribute-aliases-were-removed). Replace any `x-bf-prom-*` request headers with `x-bf-dim-*`.
  </Step>
</Steps>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
