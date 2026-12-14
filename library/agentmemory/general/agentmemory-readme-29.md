---
title: "agentmemory README: Config File"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Config File."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-28.md
  - by-subject/agentmemory/general/agentmemory-readme-30.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Config File.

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
AGENTMEMORY_LLM_PROVIDER=agent-sdk
AGENTMEMORY_AUTO_COMPRESS=true
```

LLM-written observation compression requires an active LLM provider (including this explicit subscription fallback) and AGENTMEMORY_AUTO_COMPRESS=true. A provider by itself leaves the default synthetic compression path in place.

Consolidation defaults to on when an LLM provider or the Agent SDK fallback is active. Set CONSOLIDATION_ENABLED=false to disable consolidation; other LLM operations can still run while a provider is active. Graph extraction has a separate flag:

```env
GRAPH_EXTRACTION_ENABLED=true
# CONSOLIDATION_ENABLED=false   # opt out of auto-consolidation
```

## Environment Variables

Common options for ~/.agentmemory/.env:

```env
# Semantic recall on your machine, after the first model download
EMBEDDING_PROVIDER=local

# Optional outside LLM for summaries and consolidation. A key alone does nothing;
# this line selects the provider whose key agentmemory may use.
# AGENTMEMORY_LLM_PROVIDER=anthropic

# Optional LLM-written compression; also requires an active LLM provider
# AGENTMEMORY_AUTO_COMPRESS=true

# Show only the essential MCP tools
# AGENTMEMORY_TOOLS=core

# Disable scheduled auto-forget and lesson/insight decay
# AUTO_FORGET_ENABLED=false
# AUTO_FORGET_INTERVAL_MS=3600000 (60000–2147483647 ms; invalid values use 3600000)
# LESSON_DECAY_ENABLED=false
# INSIGHT_DECAY_ENABLED=false
```

Set AGENTMEMORY_INJECT_CONTEXT=true in the host agent's environment to enable context injection through the shared hooks. Set AGENTMEMORY_ENRICH_TIMEOUT_MS there to override the PreToolUse timeout (default 2,000 ms). Setting these in the server's env file alone does not set them for hooks.

The complete reference is [.env.example](https://github.com/rohitg00/agentmemory/blob/v0.9.36/.env.example), including provider credentials, capture filters, retention, storage, team scope and optional features. AGENTMEMORY_ENV_FILE selects another file. Never commit a populated .env or bearer secret.

<h2 id="api"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-api.svg"><img src="assets/tags/section-api.svg" alt="API" height="32" /></picture></h2>

149 endpoints on port 3111. The REST API binds to 127.0.0.1 by default. Protected personal endpoints use Authorization: Bearer <secret>. Mesh sync requires an explicitly set AGENTMEMORY_SECRET on both peers. The [workspace endpoints](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) require separate per-client tokens.
