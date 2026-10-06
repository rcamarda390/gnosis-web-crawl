---
title: "Migrating to v2.0.0"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v2.0.0."
relates_to: ["bifrost-migration-guides-v2-0-0-2"]
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v2.0.0.

> Breaking changes and migration instructions for the v2.0.0 release

v2.0.0 hardens custom plugin loading against server-side request forgery (SSRF), closes a path that let an unauthenticated caller register a custom native plugin when dashboard auth is disabled or unconfigured, moves all governance APIs under a single `/api/governance` namespace, moves the plugin `HTTPTransportPreHook` phase to run after the transport authenticates the request, restructures the request `cost` object into a per-category input/output/additional breakdown, and removes legacy observability attribute aliases. This page covers the six breaking changes in this release and how to migrate.

<Note>
  **Running Bifrost Enterprise?** This page covers the OSS behavior only. See the [Enterprise v2.0.0 Migration Guide](/enterprise/migration-guides/v2.0.0) for how these changes interact with SCIM-based authentication.
</Note>

***

## Breaking Change 1: Custom Plugin Downloads Are Now SSRF-Protected

Starting in `2.0.0-prerelease3`, downloading a custom plugin binary (a `path` pointing at an http(s) URL) is hardened against server-side request forgery.

**What changed:** plugin downloads no longer succeed if the URL resolves to a loopback, private (RFC 1918), CGNAT, link-local, or otherwise non-public address.

<Note>
  **This applies to plugins defined in `config.json` too, not just ones added through the admin API.** Every custom plugin path is re-verified on every server restart, regardless of whether it was configured via `config.json` or `POST`/`PUT /api/plugins`: there is no config-file exemption from the SSRF check.
</Note>

**Who is affected:** deployments hosting a custom plugin `.so` on an internal artifact server, `localhost`, or any other private-network URL.

**How to fix it:** add the internal host to the new deploy-time allowlist, `server.plugin_download_private_allowlist` in `config.json`. Entries can be hostnames, IP addresses, or CIDR ranges.

**Before** (breaks after upgrading to `2.0.0-prerelease3` - the plugin's `path` resolves to a private-network host, so `DownloadPlugin` now refuses it):

```json theme={null}
{
  "plugins": [
    {
      "name": "internal-audit-plugin",
      "enabled": true,
      "path": "http://artifactory.internal.corp/plugins/audit.so"
    }
  ],
  "server": {}
}
```

**After** (same plugin `path`; the allowlist entry is the only change):

```json theme={null}
{
  "plugins": [
    {
      "name": "internal-audit-plugin",
      "enabled": true,
      "path": "http://artifactory.internal.corp/plugins/audit.so"
    }
  ],
  "server": {
    "plugin_download_private_allowlist": ["artifactory.internal.corp"]
  }
}
```

<Note>
  This setting is deploy-time only: it is read from `config.json`/environment at server startup and cannot be changed through the plugin admin API. An invalid entry (not a valid hostname, IP, or CIDR) fails server startup with an error naming the entry.
</Note>

## Breaking Change 1: Custom Plugin Downloads Are Now SSRF-Protected (cont. 1)

Alternatively, mount the `.so` file into the container/host and reference it by local file path instead of a URL; local paths are unaffected by this change.

<Note>
  **Custom LLM providers are not affected.** This hardening applies only to downloading native plugin (`.so`) binaries via `framework/plugins`. Custom providers (an LLM endpoint registered with a custom `base_url`, e.g. a self-hosted or OpenAI-compatible server) use a separate, unmodified mechanism (the existing per-provider `allow_private_network` setting) and are untouched by this change or by `server.plugin_download_private_allowlist`.
</Note>

***
