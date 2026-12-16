---
title: "Changelog: Upgrade notes"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Upgrade notes."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-6.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-8.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Upgrade notes.

## Upgrade notes

- MAX_OBS_PER_SESSION no longer refuses writes once a session reaches its cap. The lowest-value observations of that session are evicted to make room, so late observations in long sessions are kept (#1174 by @sbynode-ux).
- POST /agentmemory/graph/import-graphify reports truncated, limits, droppedNodes and droppedEdges when a graph is larger than AGENTMEMORY_GRAPH_IMPORT_MAX_NODES (default 5000) or AGENTMEMORY_GRAPH_IMPORT_MAX_EDGES (default 20000) (#1757).
- AUTO_FORGET_INTERVAL_MS values below 60000 or that are not numbers fall back to the hourly default instead of running the sweep every millisecond (#1744).
- The Hermes plugin manifest declares provides_hooks: [] and requires_hermes: ">=0.21.6", so hermes plugins doctor passes (#1759).
- With AGENTMEMORY_ALLOW_AGENT_SDK=true, a provider key such as OPENAI_API_KEY and no AGENTMEMORY_LLM_PROVIDER, agentmemory now runs zero-LLM instead of starting Claude Agent SDK sessions. Set AGENTMEMORY_LLM_PROVIDER to the provider whose key you want to use, or to agent-sdk to keep the fallback. Boot, doctor, status and the viewer name both choices. A key that EMBEDDING_PROVIDER reads does not count as a provider key here, so when that is the only key the fallback still starts Agent SDK sessions (#1762).
- The core tool set (AGENTMEMORY_TOOLS=core) lists 9 tools instead of 8: memory_lesson_recall joins memory_lesson_save, so a core-mode client can read the lessons it saves (#1837).

## Upgrade notes (cont. 1)

- New graph retrieval indexes are stored in 64 state scopes instead of one. Each scope holds about one 64th of the index, so the 1 GiB limit of a file-backed scope is reached far later; a very large index can still reach it. 0.9.33 and earlier cannot read the new layout, so a downgrade needs a rebuild. An index built by an earlier release keeps its single scope until you run agentmemory graph-index migrate --allow-legacy-scan; /agentmemory/status reports graph-index-scope-limit when that scope grows past 512 MiB. See docs/reliability/graph-index-migration.md (#1840).
- A stdio MCP bridge with its own AGENT_ID now sends it to the server. On a shared server, memories and actions saved through that bridge carry the bridge agent, and a bridge with AGENTMEMORY_AGENT_SCOPE=isolated filters recall, smart search and sessions by its own agent. Memories saved through such a bridge before this release have no bridge agent; pass agentId: "*" to read them. A server that runs isolated is unchanged (#1846).

## Added

- Orca plugin.integrations/orca adds an agentmemory panel to Orca: server status, search and the latest memories of the open project, sending a memory to an agent, opening the viewer, and optional capture of agent tool calls (#1774).
- README diagrams. Architecture, pipeline and stack diagrams that npm run docs:sync keeps in step with the source (#1800).
- The audit log supports more than one listener; addAuditListener returns its unsubscribe (#1788 by @zack-dev-cm, step 1 of #1741).
- POST /agentmemory/metrics/reset (optional functionId) clears the function counters and records a metrics_reset audit entry (#1794).
- AGENTMEMORY_COMPRESS_TIMEOUT_MS sets the time budget for one mem::compress run, 1000 to 600000, default 60000. Raise it for slow or local models (#1822).
- /agentmemory/status returns index.vectorBackfillReason when the vector backfill is paused, and the status page shows it (#1820).
- MCP over Streamable HTTP.POST /agentmemory/mcp is one JSON-RPC endpoint for clients that connect to an MCP server by URL. It serves the same tools, resources and prompts as the stdio bridge, answers each request with one JSON response instead of an event stream, answers notifications with an empty 202, and keeps no session state. It accepts protocol revisions 2025-03-26 to 2025-11-25 and 2026-07-28 (#1842).
- AGENTMEMORY_REFLECT_BUDGET_MS sets the time budget of a scheduled reflect run, default 600000, at least 60000 (#1832 by @MatejZeman02).
