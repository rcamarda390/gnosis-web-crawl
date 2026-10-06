---
title: "Migrating to v2.0.0: Breaking Change 2: Custom Plugin Creation and Update Now Requires Admin Authentication"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v2.0.0: Breaking Change 2: Custom Plugin Creation and Update Now Requires Admin Authentication."
relates_to: ["bifrost-migration-guides-v2-0-0", "bifrost-migration-guides-v2-0-0-3"]
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v2.0.0: Breaking Change 2: Custom Plugin Creation and Update Now Requires Admin Authentication.

## Breaking Change 2: Custom Plugin Creation and Update Now Requires Admin Authentication

Starting in `2.0.0-prerelease3`, creating or updating a custom-path plugin requires genuine admin authentication: it is no longer allowed through on a request that only passed because dashboard auth is disabled or unconfigured. Any of Bifrost's supported admin authentication methods (Basic auth or a dashboard session) satisfies this; no particular method is required.

**What changed:** `POST /api/plugins` and `PUT /api/plugins/{name}` now reject a request that sets a custom `path` if the caller reached the endpoint only because dashboard auth is disabled or unconfigured.

**Who is affected:** deployments that run with dashboard auth disabled or unconfigured and manage custom-path plugins through the admin API in that mode.

**How to fix it:** enable and configure dashboard auth, then authenticate as admin (Basic auth or a dashboard session, either is sufficient) before creating or updating a plugin with a custom `path`.

<Note>
  **Only adding or updating a custom (path-based) plugin requires admin login.** The auth check only runs when `path` is set on a non-built-in plugin: built-in plugins, and any plugin management that doesn't touch `path`, are unaffected.
</Note>

<Note>
  **Plugins defined directly in `config.json` are not affected by this specific check.** This auth requirement only runs inside the `POST /api/plugins` / `PUT /api/plugins/{name}` HTTP handlers. A plugin listed in `config.json`'s `plugins` array loads at server startup through a completely separate code path (`loadCustomPlugins`) that never calls those handlers: it loads the same way regardless of your dashboard auth configuration. (It is still subject to Breaking Change 1's SSRF check above if its `path` is a URL.)
</Note>

***

## Breaking Change 3: Governance APIs Moved to the `/api/governance` Namespace

Governance APIs now use the same `/api/governance/*` namespace in Bifrost Open Source and Bifrost Enterprise. Shared resources have one path and one wire contract; Enterprise installs edition-specific handlers and adds relationship routes beneath the same resources.

**What changed:** governance resources that were served from top-level paths (`/api/teams`, `/api/users`, `/api/roles`, `/api/audit-logs`, and others) moved under `/api/governance`. Team and User list endpoints also switched to `limit`/`offset` pagination on their canonical paths.

**Who is affected:** any API client, script, Postman collection, or UI caller that talks to governance endpoints directly.

**How to fix it:** move callers to the canonical paths in the mapping table below, and update Team/User list pagination parameters.

## Compatibility window

Legacy Enterprise paths remain executable aliases for one complete GA release. Aliases execute the same handler directly, including mutating requests, and return:

* `Deprecation: true`
* `Link: </api/governance/...>; rel="successor-version"` ([RFC 5829](https://www.rfc-editor.org/rfc/rfc5829))

Alias use is also logged as structured telemetry. Migrate first-party and external clients during this window. The aliases are planned for removal in the following major release.

To find alias traffic in your own clients, check responses for the presence of the `Deprecation` header and follow the `successor-version` link to the path you should call instead.

<Warning>
  The former user-governance policy paths conflict with canonical User CRUD. They do not have compatibility aliases. Move `POST /api/governance/users` and `PUT|DELETE /api/governance/users/{user_id}` policy calls to `/api/governance/users/{user_id}/governance` when upgrading.
</Warning>
