---
title: "Configuration: Auth"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Auth."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-4.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Auth.

## Auth

Auth is on by default. When AGENTMEMORY\_SECRET is unset, the server generates a random secret into ~/.agentmemory/secret (mode 0600) on first start. Most bundled clients read it for loopback URLs: the CLI, the viewer, the hooks, the MCP server and the @agentmemory/mcp shim, the configs agentmemory connect writes, and the bundled integrations. Clients resolve the secret in the same order as the server: the environment, then ~/.agentmemory/.env, then the generated file. The stored secret is only ever sent to loopback URLs. The Hermes native provider is an exception to local discovery: configure its credential through hermes memory setup.
To call the API by hand:
```bash theme={"dark"}
# With the default generated secret; use your configured value if you set one.
read -r AGENTMEMORY\_SECRET < "$HOME/.agentmemory/secret"
curl -H "Authorization: Bearer $AGENTMEMORY\_SECRET" http://localhost:3111/agentmemory/status
```
| Variable | Effect |
| - | - |
| AGENTMEMORY\_SECRET | Bearer token required on the REST API, viewer, and all integration plugins. An explicit value always wins over the generated file |
| VIEWER\_ALLOWED\_ORIGINS | Comma-separated extra origins allowed to write through the REST API and viewer (for example https://memory.example.com) |
| AGENTMEMORY\_IMPORT\_ROOT | Extra directories allowed for /compress-file, /replay/import-jsonl, /graph/import-graphify, the Obsidian export, and /migrate, beyond the data dir and ~/.agentmemory. Separate several with : (; on Windows) |
Writes with a body (POST, PUT, PATCH, DELETE) must send Content-Type: application/json, and a present Origin header must be a loopback origin for the configured ports, the viewer's own origin, or one listed in VIEWER\_ALLOWED\_ORIGINS. Clients that send no Origin header skip the origin check but still need the JSON content type for writes with a body.
> [!WARNING]
>

## Auth (cont. 1)

> Mesh sync still requires an explicit AGENTMEMORY\_SECRET on both peers. Remote (non-loopback) access to any endpoint needs AGENTMEMORY\_SECRET set explicitly too, since the generated file is never sent off loopback.
With AGENTMEMORY\_SECRET set and a non-loopback http:// AGENTMEMORY\_URL, the CLI, MCP REST proxy and @agentmemory/mcp, agentmemory-fs-watcher, OpenCode capture plugin, Claude Code plugin bridge, and hooks refuse instead of sending the bearer token in clear text. Use https:// or a loopback tunnel (such as SSH to http://localhost:3111). Without a secret, plain-HTTP LAN and Docker URLs such as http://agentmemory:3111 work as before. OpenClaw, Hermes, and Oh My Pi warn unless AGENTMEMORY\_REQUIRE\_HTTPS=1.

## Search tuning

| Variable | Effect |
| - | - |
| BM25\_WEIGHT | Hybrid search weight for the BM25 leg (0.4) |
| VECTOR\_WEIGHT | Hybrid search weight for the vector leg (0.6) |
| AGENTMEMORY\_GRAPH\_WEIGHT | Weight of graph matches in hybrid recall (0.3); 0 skips graph retrieval |
| AGENTMEMORY\_GRAPH\_BUDGET\_MS | Time budget for optional graph enrichment per search request, in whole milliseconds (500; accepted range 100–10,000). When exhausted, mem::search returns graph\_skipped: true and mem::smart-search returns graphSkipped: true. Forwarded by Compose, docker-compose.yml, Coolify, and worker-compose.yaml |
| TOKEN\_BUDGET | Max tokens injected via mem::context per session (2000) |
| MAX\_OBS\_PER\_SESSION | Per-session observation cap (500). At the cap, the lowest-value observations of that session are evicted to make room for new ones. 0 means no cap |
| SUMMARIZE\_CHUNK\_SIZE | Sessions larger than this are chunked and map-reduced during summarize (400) |
| SUMMARIZE\_CHUNK\_CONCURRENCY | Parallel chunk LLM calls during chunked summarize (6) |
