---
title: "v2.3.1: ✨ Features (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: ✨ Features (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-3.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: ✨ Features (cont. 1).

## ✨ Features (cont. 1)

* Virtual Key Metadata - Virtual keys carry string key/value metadata (for example cost_center, owner; keys use letters, digits, ., _ and -, values up to 512 characters, up to 50 entries) set from config.json, Helm (bifrost.governance.virtualKeys[].metadata), the API (omit to keep, {} to clear) or the virtual key sheet. The list API filters by metadata_<key>=<value> and search matches metadata. Each log carries a snapshot of its key's metadata, so logs and spend filter by it, and the key's values override x-bf-lh-*, logging headers and x-bf-dim-* dimensions so callers cannot spoof attribution (thanks [@jimseiwert](https://github.com/jimseiwert)!)
* News Feeds - The notification tray has a News tab with product and provider announcements from RSS and Atom feeds (Bifrost, OpenAI, Anthropic, Gemini and Cursor built in). Admins toggle built-in feeds and add custom ones with their own logo; the gateway fetches, caches and merges them server-side through /api/rss/feeds and /api/rss/items
* Code Mode Scripting - The Starlark sandbox adds the json and math modules. A failed nested tool call reaches the script as an error value (hasattr(r, "error"), r.error) instead of a plain string, the executeToolCode reply carries only what the script prints and returns, runtime errors include a Python-style traceback, and error hints match the messages the interpreter actually emits
* Native Decisions on Azure and Databricks - /v1/decisions reaches Microsoft's Microsoft-Decision-1 on Azure (Foundry /providers/microsoft/v1/systemone, with API key, Entra ID or managed identity auth) and Databricks ai_decide. Typesafe accepts images by reference and answers box questions
* Vertex Session Routing - Vertex keys accept use_session_routing: true, which sends the request's prompt cache key as sessionId on Gemini generateContent calls so requests sharing a prefix reach the same replica's implicit cache. Off by default, since Google enables it per project

## ✨ Features (cont. 2)

* Secret References in Extra Headers - network_config.extra_headers values accept env. and vault. references. Values are masked in API responses and restored on save, and the network form and the Databricks and Cloudflare migration planners treat masked values as unreadable
* Prompt Caching on Tool Calls - cache_control on an assistant message's tool_calls entry on /v1/chat/completions now reaches the Anthropic and Bedrock tool_use block instead of being dropped
* Mistral Thinking Blocks - Mistral streams that carry thinking blocks in delta.content arrays map them to reasoning instead of failing, and assistant reasoning is dropped before a request is sent, so replayed multi-turn conversations no longer hit Mistral's 422 extra_forbidden
* Observability Attributes - Spans and Prometheus metrics carry the stored prompt a request ran (bifrost.prompt.id, name, version), MCP spans carry the client name and bifrost.mcp.tool.is_error when a tool reports failure, and the inbound W3C tracestate is captured for connectors. A2A operations export bodies, stream updates and the a2a.client.operation.duration metric to OTel, Maxim and telemetry, and gRPC ingress keeps caller request and trace IDs
* Calendar Date Presets - The date filter adds Today, This week and This month. The server resolves them in the caller's time zone
* MCP OAuth Redirect URI Wildcard - oauth2_server_config.allowed_redirect_uris syncs from config.json and accepts a bare "*" to approve any remote callback (shape checks still apply; partial patterns return 400). A startup warning and a dashboard alert flag the wildcard, and the MCP settings page has an Allowed redirect URIs input
* Antigravity Client Detection - Requests from Antigravity CLI and Antigravity Desktop are logged as their own apps instead of Other or Gemini CLI, including behind the edge proxy
