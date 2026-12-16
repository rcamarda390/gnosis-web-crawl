---
title: "REST API: Authentication and request rules"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/rest-api.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use REST API: Authentication and request rules."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api-3.md
---

# REST API

> Source: https://www.agent-memory.dev/docs/rest-api.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use REST API: Authentication and request rules.

## Authentication and request rules

GET /agentmemory/livez is a public liveness probe; it does not check storage or providers. GET /agentmemory/health returns authenticated health and function metrics. GET /agentmemory/status returns authenticated diagnostics and suggested fixes (HTML for browsers, JSON otherwise).

When AGENTMEMORY_SECRET is unset, the server generates a secret into ~/.agentmemory/secret (mode 0600) on first start, and most bundled clients read it for loopback calls. The Hermes native provider uses its own credential setup. Protected requests need Authorization: Bearer <secret> using the configured secret, or the generated file when no explicit secret was set. An explicit AGENTMEMORY_SECRET always wins, and mesh sync endpoints require one set explicitly on both peers. See [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md) for how clients resolve the secret.

Writes with a body need Content-Type: application/json (a charset parameter is fine), and a present Origin header must be a loopback origin for the configured ports, the viewer's own origin, or listed in VIEWER_ALLOWED_ORIGINS. Requests that send no Origin header skip the origin check but still need the JSON content type for writes with a body. See [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

/compress-file, /replay/import-jsonl, /graph/import-graphify, the Obsidian export, and /migrate only accept paths inside the data dir, ~/.agentmemory, or a directory listed in AGENTMEMORY_IMPORT_ROOT; /replay/import-jsonl also keeps its default ~/.claude/projects. See [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

## Make your first request

Follow [Save and recall with the API](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-save-and-recall.md) for runnable curl and JavaScript examples, expected response fields, and cleanup. It saves a known fact before searching, so you can verify that the returned ID and content match.

POST /agentmemory/remember and the search routes accept project and agentId for scoping. Use consistent values as described in [Keep project context](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md). remember, search, smart-search, and sessions also accept callerAgentId, a default agent that applies only when the call has no agentId and the server does not run isolated. The stdio MCP server sends it; see [Provenance](by-subject/agentmemory-site/docs/agentmemory-site-docs-provenance.md).
