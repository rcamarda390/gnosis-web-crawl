---
title: "v2.1.0"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-2.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0.

> v2.1.0 changelog - 2026-09-08

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.1.0
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.1.0
> docker run -p 8080:8080 maximhq/bifrost:v2.1.0
> ```

Bifrost(HTTP)

2.1.0

## ✨ Features

* Virtual MCPs - Replace MCP Tool Groups with named tool bundles drawn from one or more MCP clients, managed at /api/mcp/virtual-mcps, declared under mcp.virtual_mcps in config.json (mcp.tool_groups is deprecated) and Helm bifrost.mcp.virtualMcps, assignable to virtual keys from the VK sheet, and served at /mcp/<endpoint_slug>. Direct MCP clients also get an endpoint_slug and are reachable at /mcp/<slug>. Tool whitelisting is now explicit: ["*"] grants all tools, [] grants none, a named list grants exactly those. Disabled clients and stale definitions are never served. /workspace/mcp-tool-groups redirects to the new Virtual MCPs page
* Databricks Provider - First-class databricks/<model> provider covering Model Serving and Unity AI Gateway with PAT or OAuth M2M auth via databricks_key_config (workspace_url, api_format, client_id/client_secret, forward_gateway_tags). Requests are sanitized per model against datasheet capabilities, reasoning_effort is translated to Anthropic thinking on Claude endpoints, remote images are inlined, native Responses calls fall back to chat emulation, and upstream error messages are surfaced. The UI adds the key form and a guided migration from a custom provider named databricks
* Semantic Complexity Routing - The keyword scorer in the complexity router is replaced by an embedding-based classifier over three tiers with curated exemplar phrases (backfilled by migration, 750 combined phrase cap), a pluggable vector store including an embedded chromem backend with cross-node warm coordination, an optional LLM classifier fallback (semantic.fallback: llm), and session-aware routing that keeps a session at its highest observed tier. New status, generations and retry endpoints under /api/routing/complexity-analyzer-*, complexity_* log columns and filters, and routing embedding/LLM request and cost counters. tier_boundaries is deprecated and ignored
  > [!WARNING]
  >

## ✨ Features (cont. 1)

  > The routing metadata field on responses and log rows is renamed from routing_debug to routing_metadata with no alias. Governance error codes virtual_key_not_found and virtual_key_blocked are renamed to access_not_found and access_blocked. Update any consumer matching on those names.
* Per-Request Grants - Every request now settles its identity (virtual key, MCP JWT, WebSocket key, ephemeral secret, GenAI session) onto one resolved access grant that governance checks, charges and filters with, so checked and billed limits cannot diverge and async jobs, WebRTC relays and WebSocket upgrades keep their identity. MCP runs a single shared server with tool visibility decided per request by governance admission, and every models listing (including integration routes) is narrowed by resolved access. allow_on_all_virtual_keys on MCP clients is renamed to allow_by_default (old key still accepted), and the list filter all_virtual_keys becomes allowed_by_default
* Virtual Key Rotation Cooldown - New client.vk_rotation_cooldown setting (duration string, e.g. "5m"): after a rotation the previous key value keeps authenticating until the grace window expires. config.json VK sync now treats a changed value as an explicit rotation (with console warning) and recognizes the previously rotated-out value as "no change".
* Scheduled Virtual Key Rotation - Access profiles gain auto_rotation_interval (1h to 365d, off by default) with next_rotation_at and read-only last_rotation_at. A background job rotates managed keys in batches, honours the rotation cooldown, posts dashboard notifications and advances the schedule; a manual rotation inside the window is respected
