---
title: "Migrating to v2.0.0: Skills Marketplace URL Migration"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v2.0.0: Skills Marketplace URL Migration."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0-7.md
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v2.0.0: Skills Marketplace URL Migration.

## Skills Marketplace URL Migration

During the database migration, Bifrost copies a nonempty mcp_external_client_url into an empty skills_external_client_url. It preserves the MCP value and any explicitly configured skills URL.

After migration, the two settings are independent. Changing the MCP URL does not update the skills URL. If no MCP URL is available to copy, set Skills → Skills Settings → External Client URL before registering a marketplace. Skill management and direct downloads remain available without this URL.

See [Skills Repository marketplace access](by-subject/bifrost/features/bifrost-features-skills-repository.md) for configuration and Git prerequisites.

## Migration Checklist

1. Check for internally-hosted custom plugins

Look at every entry in config.json's plugins list (or the equivalent admin-API-managed plugin configs) for a path that is an http:// or https:// URL pointing at a private, loopback, or otherwise internal address.

2. Allowlist internal plugin hosts, or switch to a local file path

For any internal URL found above, add the host (or its CIDR) to server.plugin_download_private_allowlist in config.json, or mount the binary locally and use a file path instead.

3. Confirm dashboard auth is configured before creating a custom-path plugin

If dashboard auth is disabled or unconfigured, POST /api/plugins and PUT /api/plugins/{name} will now reject any request that sets a custom path. Enable dashboard authentication first if you need to register a plugin with a custom binary path.

4. Move credential work in custom plugins to HTTPTransportPreAuthHook

Grep your plugins for writes to x-bf-vk, Authorization, x-api-key, x-goog-api-key, or api-key inside HTTPTransportPreHook. Any you find must move to HTTPTransportPreAuthHook — the rename is the whole migration, and the failure mode if you miss one is silent.

5. Move governance API callers to canonical /api/governance paths

Update API clients, scripts, Postman collections, and UI callers using the endpoint mapping. On Enterprise, upgrade so it installs its Team read handler before Open Source route registration.

6. Replace page with offset on canonical Team and User list requests

Canonical Team and User list endpoints use limit and zero-based offset. Audit logs are unchanged and keep one-based page.

7. Grant VirtualKeys:View where a user's virtual keys are read

Any role or API key that reads /api/governance/users/{user_id}/virtual-keys with only Users permission needs VirtualKeys:View added (see Permissions).

8. Monitor deprecated-route telemetry until alias traffic reaches zero

## Migration Checklist (cont. 1)

Legacy governance paths remain executable aliases for one complete GA release and return a Deprecation header. They are planned for removal in the following major release.

9. Update consumers of the request cost object

Any client parsing cost / token_usage.cost, or Go code reading schemas.BifrostCost, must move from the flat fields (input_tokens_cost, reasoning_tokens_cost, ...) to the nested input/output/additional shape (see the JSON field mapping).

10. Update custom log store implementations for the new BulkUpdateCost signature

If you implement framework/logstore.LogStore, change BulkUpdateCost to take map[string]CostUpdate and read each value's Total, Input, Output, and Additional. CostUpdateFromBreakdown belongs in the caller that builds the update map, not the implementation.

11. Migrate legacy observability attribute and custom-label keys

Update dashboards, alerts, collector processors, recording rules, and Go integrations to use the canonical observability keys. Replace any x-bf-prom-* request headers with x-bf-dim-*.

12. Verify the skills marketplace URL if using marketplaces

Check the migrated client.skills_external_client_url, or set it explicitly before registering a marketplace. See Skills Marketplace URL Migration.
