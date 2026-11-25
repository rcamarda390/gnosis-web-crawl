---
title: "agentmemory README: Ports"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Ports."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-22.md
  - by-subject/agentmemory/general/agentmemory-readme-24.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Ports.

## Ports

The API and viewer bind to loopback by default.

| Port | Purpose | Env override |
|---|---|---|
| 3111 | REST API, MCP HTTP and live viewer events | III_REST_PORT |
| 3113 | Viewer UI | III_VIEWER_PORT |

--port <N> sets the REST port and defaults the viewer to N+2. Use --instance N for a separate runtime. Internal runtime listeners must remain private; see the [deployment guide](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/README.md) before exposing the service remotely.

## Storage backend: file (default) vs Redis

The default file store needs no separate database service. Redis is optional with AGENTMEMORY_STATE_BACKEND=redis and AGENTMEMORY_REDIS_URL. Changing backends does not copy existing memories. Follow the [storage and backup guide](by-subject/agentmemory/docs/agentmemory-docs-reliability-state-storage.md) for persistence settings, Redis limitations and authenticated export/import.

## Config File

Put agentmemory runtime configuration in ~/.agentmemory/.env instead of exporting variables in every shell. If the viewer shows a setup hint like export ANTHROPIC_API_KEY=..., copy it into this file as ANTHROPIC_API_KEY=... without the export prefix, add AGENTMEMORY_LLM_PROVIDER=anthropic to select it, then restart agentmemory. Set AGENTMEMORY_ENV_FILE to use another env-file path.

Process environment variables take precedence over values in the file. Restart the server after changing its configuration.

On Windows, the same file lives at %USERPROFILE%\.agentmemory\.env:

```powershell
New-Item -ItemType Directory -Force $HOME\.agentmemory
notepad $HOME\.agentmemory\.env
```

To test with a Claude Code Pro/Max subscription instead of an API key, opt in explicitly:

```env
AGENTMEMORY_ALLOW_AGENT_SDK=true
AGENTMEMORY_AUTO_COMPRESS=true
```

LLM-written observation compression requires both lines: access to an LLM provider (including this explicit subscription fallback) and AGENTMEMORY_AUTO_COMPRESS=true. A provider by itself leaves the default synthetic compression path in place.

Consolidation (graph nodes, lessons, crystals) is on by default whenever an LLM provider is selected with AGENTMEMORY_LLM_PROVIDER, or the Agent SDK fallback is on with AGENTMEMORY_ALLOW_AGENT_SDK=true. Explicitly opt out with CONSOLIDATION_ENABLED=false if you want LLM-free operation. Graph extraction is a separate flag:

```env
GRAPH_EXTRACTION_ENABLED=true
# CONSOLIDATION_ENABLED=false   # opt out of auto-consolidation
```

## Environment Variables

Common options for ~/.agentmemory/.env:

```env
# Semantic recall on your machine, after the first model download
EMBEDDING_PROVIDER=local

# Optional automatic context injection through the shared hooks
# AGENTMEMORY_INJECT_CONTEXT=true
# Set the PreToolUse timeout in the hook process environment, not this server file:
# AGENTMEMORY_ENRICH_TIMEOUT_MS=2000 (default 2000 ms)

# Optional outside LLM for summaries and consolidation. A key alone does nothing;
# this line selects the provider whose key agentmemory may use.
# AGENTMEMORY_LLM_PROVIDER=anthropic

# Optional LLM-written compression; also requires AGENTMEMORY_LLM_PROVIDER
# AGENTMEMORY_AUTO_COMPRESS=true

# Show 8 essential MCP tools instead of the default 54
# AGENTMEMORY_TOOLS=core

# Disable scheduled auto-forget and lesson/insight decay
# AUTO_FORGET_ENABLED=false
# LESSON_DECAY_ENABLED=false
# INSIGHT_DECAY_ENABLED=false
```

The complete reference is [.env.example](https://github.com/rohitg00/agentmemory/blob/HEAD/.env.example), including provider credentials, capture filters, retention, storage, team scope and optional features. AGENTMEMORY_ENV_FILE selects another file. Never commit a populated .env or bearer secret.

<h2 id="api"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-api.svg"><img src="assets/tags/section-api.svg" alt="API" height="32" /></picture></h2>

147 endpoints on port 3111. The REST API binds to 127.0.0.1 by default. Protected endpoints require Authorization: Bearer <secret>, and mesh sync endpoints require an explicitly set AGENTMEMORY_SECRET on both peers.
