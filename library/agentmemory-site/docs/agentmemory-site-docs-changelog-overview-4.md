---
title: "agentmemory changelog and release notes: Upgrade notes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Upgrade notes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-3.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-5.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Upgrade notes.

## Upgrade notes

\* \*\*Session cap evicts instead of refusing.\*\* When a session reaches MAX\_OBS\_PER\_SESSION, agentmemory removes the lowest-value observations of that session to make room. Late observations in long sessions are kept.
\* \*\*New graph index layout.\*\* A new graph retrieval index is stored in 64 parts instead of one, so it reaches the 1 GiB limit of a file-backed store far later. Version 0.9.33 and earlier cannot read this layout, so a downgrade needs a rebuild. An index from an earlier release keeps its old layout until you run agentmemory graph-index migrate --allow-legacy-scan. See [First start after an upgrade](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).
\* \*\*MCP agent names reach the server.\*\* A stdio MCP server with its own AGENT\_ID now sends it. On a shared server, memories and actions saved through it carry that agent. Memories saved this way before this release have no agent; pass agentId: "\*" to read them. A server that runs with AGENTMEMORY\_AGENT\_SCOPE=isolated is unchanged. See [Provenance](by-subject/agentmemory-site/docs/agentmemory-site-docs-provenance.md).
\* \*\*Core tool set has 9 tools.\*\* memory\_lesson\_recall joins AGENTMEMORY\_TOOLS=core, so a core-mode client can read the lessons it saves. See [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
\* \*\*Agent SDK fallback no longer overrides a provider key.\*\* With AGENTMEMORY\_ALLOW\_AGENT\_SDK=true, a provider key, and no AGENTMEMORY\_LLM\_PROVIDER, agentmemory runs without an LLM. Set AGENTMEMORY\_LLM\_PROVIDER to the provider you want, or to agent-sdk to keep the fallback.
\* \*\*AUTO\_FORGET\_INTERVAL\_MS\*\* values below 60000, or values that are not numbers, fall back to the hourly default.
\* \*\*Large Graphify imports are cut to a limit.\*\* POST /agentmemory/graph/import-graphify reports truncated, limits, droppedNodes, and droppedEdges when a graph is larger than AGENTMEMORY\_GRAPH\_IMPORT\_MAX\_NODES (5000) or AGENTMEMORY\_GRAPH\_IMPORT\_MAX\_EDGES (20000).

## New features

\* \*\*MCP over Streamable HTTP.\*\* POST /agentmemory/mcp serves the same tools, resources, and prompts as the stdio server, for clients that connect by URL. See [Connect by URL](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md).
\* \*\*Orca plugin.\*\* An agentmemory panel in Orca shows server status, search, and the latest memories of the open project, and can capture agent tool calls. See [integrations/orca](https://github.com/rohitg00/agentmemory/tree/main/integrations/orca).
\* \*\*Time budgets for slow models.\*\* AGENTMEMORY\_COMPRESS\_TIMEOUT\_MS sets the budget of one compression run and AGENTMEMORY\_REFLECT\_BUDGET\_MS the budget of a scheduled reflection. See [LLM provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
\* \*\*Reset function counters.\*\* POST /agentmemory/metrics/reset clears the function counters and writes an audit entry.
\* \*\*Status explains a paused vector backfill.\*\* GET /agentmemory/status returns index.vectorBackfillReason, and the status page shows it.
