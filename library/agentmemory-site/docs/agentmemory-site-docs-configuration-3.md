---
title: "Configuration: Embedding provider"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Embedding provider."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-4.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Embedding provider.

## Embedding provider

Embeddings run only for the provider EMBEDDING_PROVIDER names. agentmemory never picks an embedding provider from a key alone. Set EMBEDDING_PROVIDER=local to use the on-device Xenova/all-MiniLM-L6-v2 model (384 dimensions) without an API key and without sending anything off your machine. With EMBEDDING_PROVIDER unset, search uses BM25 and the graph. If a cloud embedding key is present without a choice, startup, agentmemory doctor, and agentmemory status show the line to add.

| Variable | Effect |
| - | - |
| EMBEDDING_PROVIDER | local (on-device), or a cloud provider: openai, voyage, cohere, gemini, or openrouter. A cloud provider also needs its key |
| VOYAGE_API_KEY | Voyage embeddings, optimized for code |
| COHERE_API_KEY | Cohere embeddings |
| OPENAI_EMBEDDING_MODEL | Embedding model when provider is openai (text-embedding-3-small) |
| OPENAI_EMBEDDING_DIMENSIONS | Required when the model is not in the known-models table (1536) |
| OPENAI_EMBEDDING_API_KEY | Embeddings-only key; wins over OPENAI_API_KEY for embeddings. A blank value counts as unset |
| OPENROUTER_EMBEDDING_MODEL | Embedding model when provider is openrouter |

## Auth

Auth is on by default. When AGENTMEMORY_SECRET is unset, the server generates a random secret into ~/.agentmemory/secret (mode 0600) on first start. Most bundled clients read it for loopback URLs: the CLI, the viewer, the hooks, the MCP server and the @agentmemory/mcp shim, the configs agentmemory connect writes, and the bundled integrations. Clients resolve the secret in the same order as the server: the environment, then ~/.agentmemory/.env, then the generated file. The stored secret is only ever sent to loopback URLs. The Hermes native provider is an exception to local discovery: configure its credential through hermes memory setup.

To call the API by hand:

```bash theme={"dark"}
# With the default generated secret; use your configured value if you set one.
read -r AGENTMEMORY_SECRET < "$HOME/.agentmemory/secret"
curl -H "Authorization: Bearer $AGENTMEMORY_SECRET" http://localhost:3111/agentmemory/status
```

| Variable | Effect |
| - | - |
| AGENTMEMORY_SECRET | Bearer token required on the REST API, viewer, and all integration plugins. An explicit value always wins over the generated file |
| VIEWER_ALLOWED_ORIGINS | Comma-separated extra origins allowed to write through the REST API and viewer (for example https://memory.example.com) |
| AGENTMEMORY_IMPORT_ROOT | Extra directories allowed for /compress-file, /replay/import-jsonl, /graph/import-graphify, the Obsidian export, and /migrate, beyond the data dir and ~/.agentmemory. Separate several with : (; on Windows) |

Writes with a body (POST, PUT, PATCH, DELETE) must send Content-Type: application/json, and a present Origin header must be a loopback origin for the configured ports, the viewer's own origin, or one listed in VIEWER_ALLOWED_ORIGINS. Clients that send no Origin header skip the origin check but still need the JSON content type for writes with a body.

## Auth (cont. 1)

> [!WARNING]
>
> Mesh sync still requires an explicit AGENTMEMORY_SECRET on both peers. Remote (non-loopback) access to any endpoint needs AGENTMEMORY_SECRET set explicitly too, since the generated file is never sent off loopback.

With AGENTMEMORY_SECRET set and a non-loopback http:// AGENTMEMORY_URL, the CLI, MCP REST proxy and @agentmemory/mcp, agentmemory-fs-watcher, OpenCode capture plugin, Claude Code plugin bridge, and hooks refuse instead of sending the bearer token in clear text. Use https:// or a loopback tunnel (such as SSH to http://localhost:3111). Without a secret, plain-HTTP LAN and Docker URLs such as http://agentmemory:3111 work as before. OpenClaw, Hermes, and Oh My Pi warn unless AGENTMEMORY_REQUIRE_HTTPS=1.
