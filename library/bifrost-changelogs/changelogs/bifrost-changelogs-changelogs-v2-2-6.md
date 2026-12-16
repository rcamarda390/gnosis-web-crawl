---
title: "v2.2.6"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.6.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.6."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6-2.md
---

# v2.2.6

> Source: https://docs.getbifrost.ai/changelogs/v2.2.6.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.6.

> v2.2.6 changelog - 2026-10-06

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.2.6
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.2.6
> docker run -p 8080:8080 maximhq/bifrost:v2.2.6
> ```

Bifrost(HTTP)

2.2.6

## ✨ Features

* OSS Management API Setup Lock - While dashboard auth is not active (no admin account, or auth disabled), every non-public /api call on OSS Bifrost now needs the setup token, sent as the X-Bifrost-Setup-Token header or as the bifrost_setup_session cookie the dashboard gets from POST /api/session/setup. A missing token returns 401. A wrong token, or no token set on the server, returns 403. /health, /api/version, the session login routes, /.well-known/* and whitelisted routes stay public. The lock lifts as soon as an enabled admin is saved
  > [!WARNING]
  >
  > Migration: set setup_token in config.json (or BIFROST_SETUP_TOKEN) and restart. Then either enable dashboard auth, or send X-Bifrost-Setup-Token from scripts and API clients that call /api with auth off. Enterprise is not affected by the lock.
* Inference Auth On by Default - enforce_auth_on_inference now defaults to true for fresh deployments when config.json leaves it out, file-only deployments included. Creating the first enabled admin also turns inference auth on unless the request sets it explicitly. Inference without a credential then returns 401. A stored database value always wins, and an explicit false is always kept. This also applies to Bifrost Enterprise
  > [!WARNING]
  >
  > Migration: to keep unauthenticated inference, set "enforce_auth_on_inference": false in config.json, or send it explicitly when creating the first admin.
* OAuth Discovery Requires issuer\_url - When mcp_server_auth_mode is oauth or both, oauth2_server_config.issuer_url must be set to a non-empty value. Config load fails and PUT /api/config rejects the save otherwise. The issuer is never derived from the request Host header any more, and discovery responses carry Cache-Control: no-store
  > [!WARNING]
  >
  > Migration: set oauth2_server_config.issuer_url (env syntax env.MY_VAR works) before upgrading any deployment that has MCP OAuth discovery enabled, or the server will not start.

## ✨ Features (cont. 1)

* Provider Dial Target and Proxy Changes Need Real Auth - With dashboard auth off, these changes now return 403 unless the request carries a genuine admin credential (a session, or the OSS setup token): provider base_url, allow_private_network, key endpoint URLs (Ollama, SGL, vLLM, Azure, etc.), provider proxy, custom CA certs, skipped TLS verification, absolute request_path_overrides, and enabling the global proxy with a URL
* Private Framework Config URLs Rejected - pricing_url, model_parameters_url and mcp_library_url are now checked at save time and at dial time against private, link-local and CGNAT addresses, and redirects are not followed. Air-gapped setups should use file:// URLs
* Semantic Cache Scoped per Virtual Key - Cache buckets are now partitioned by virtual key, so a shared cache_key or default_cache_key no longer serves one virtual key's cached response to another. Entries written before the upgrade under a virtual key are not reused, so expect a cold cache. Unscoped cache keys that start with vk: are moved to raw:vk:. A per-request threshold override can only raise the configured threshold, and is capped at 1.0
* zstd Decoder Window Cap - zstd-compressed bodies whose frame header asks for a window above 100 MiB are rejected before any allocation
* Dashboard Setup Session - The login page has a new setup screen that trades the setup token for a 12-hour HttpOnly; SameSite=Strict cookie. The cookie is signed with a key derived from the token, so the browser never stores the token itself. A sidebar card flags missing dashboard auth until an admin exists. GET /api/session/is-auth-enabled now reports setup_required and setup_token_configured, and PUT /api/config accepts a setup-token request as first-admin proof
