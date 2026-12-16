---
title: "v2.0.0: ✨ Features (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: ✨ Features (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-4.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: ✨ Features (cont. 3).

## ✨ Features (cont. 3)

* Datasheet-Backed Compatibility - Anthropic, Bedrock, Cohere and Gemini request shaping (adaptive thinking, native effort, disable-reasoning, mid-conversation system turns, computer-use and text-editor tool generations, default max output tokens, tool validation) is resolved from model capabilities instead of hardcoded model-name checks
* Reasoning Effort None - Models that reason by default but do not support reasoning with tool calls get reasoning.effort: "none" when they advertise supports_none_reasoning_effort, instead of losing reasoning entirely
* HTTP Transport Pre-Auth Hook - New HTTPTransportPreAuthHook plugin phase runs before transport authentication so plugins can inject credentials such as x-bf-vk; a virtual-key-from-config native plugin example ships alongside it
* Plugin Inject Limits - Per-plugin semaphore_size and inject_timeout on PluginConfig bound observability Inject calls so a hung connector releases its slot
* Harness Session Autodetection - Claude Code, Codex CLI and OpenCode session headers populate the session ID when x-bf-session-id is absent
* Auth and Model Check Skip Paths - Context keys let trusted internal callers bypass auth resolution, and let evaluate-only requests such as /inspect bypass the virtual key provider and model allowlists while budgets and rate limits still apply
* Passthrough Encoding Negotiation - Forwarded Accept-Encoding is filtered to decodable codecs (gzip, deflate, brotli, zstd; gzip and identity for streams) and chained content encodings are decoded
* Routing Plugin - Routing rules and the complexity router live in a dedicated routing plugin that runs after governance so rules evaluate on the fully stamped context; endpoints moved to /api/routing/rules and /api/routing/complexity-analyzer-config with deprecated /api/governance/* aliases; complexity routing now reads the text of mixed text+image turns

## ✨ Features (cont. 4)

* Dimension Scope Ceiling - Grouped log analytics (rankings, histograms, key pairs) are bounded to the customer, team, business unit, user and virtual key ids the caller may see
* MCP Per-User OAuth and Token Exchange - MCP clients can hold per-user OAuth credentials and per-user headers, configurable from config.json as well as the UI, with a documented shared vs per-identity token lookup contract, oauth_config.resource (RFC 8707), VK/Users filters on the OAuth Grants and MCP Auth Sessions sidebars and one shared create/install client form; token_exchange gains use_idp_credentials to reuse SSO login app credentials for providers such as Microsoft Entra ID (client_id becomes optional) and combines offline_access with <audience>/.default for Entra OBO; shared-OAuth clients show needs_reauth when their token row is invalidated, Reauthorize is limited to shared clients, the OAuth flow claim is atomic against concurrent reauth, stored scopes survive a decode failure, and credential caches propagate cancellation and version their entries
* MCP Connection Lifecycle and Tool Discovery - Discovered tools persist and resync uniformly across all client types through a hash-gated core callback, surviving restarts and propagating across a cluster; connections use make-before-break reconnects with ephemeral clients rebuilt across the whole connect+init retry, last-known tool maps preserved, connect attempts bound to entry identity and background reconnects deduped; needs_session_stickiness is pinned across config.json reconciliation; updating static headers on a sticky client pre-flight verifies the new credential and swaps it onto the live connection, per-call shared-credential clients refresh tools synchronously, and a failed enable parks the client at Disabled so it can be retried; the global tool_sync_interval hot-reloads and re-times running checkers; state badges render with spaces and the disconnected filter bucket is now unstable
