---
title: "agentmemory changelog and release notes: Changes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Changes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-10.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-12.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Changes.

## Changes

\* \*\*iii engine 0.22.1.\*\* /agentmemory/\* no longer returns 404 after an engine reconnect. The first start downloads the new engine.
\* \*\*Runtime config is re-seeded on every start\*\*, so --port, --instance and data-dir changes always take effect.
\* \*\*The engine starts quiet\*\*, with update checks and anonymous telemetry off.
\* \*\*Changed response shapes.\*\* Deletes report only records actually removed, with notFound and failed lists. GET /agentmemory/audit returns { entries, ... }. GET /agentmemory/memories returns newest first with a nextCursor. Oversized exports return 413. Ending an unknown session returns ended: false. See [REST API](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md) and [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
\* \*\*Performance.\*\* Faster, smaller saves for vectors, the search index and the audit log. Large stores no longer hit a size limit at about 49,000 vectors.
\* \*\*New tuning variables\*\* for audit retention, save intervals and vector buckets. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).

## Security

\* \*\*Request checks.\*\* Writes validate origin and content type, and file paths are confined to allowed folders. See [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).
\* \*\*Secret scrubbing on every write\*\*, including summaries, crystals, graph text and image descriptions. Private key blocks and credentials in URLs are now caught.
\* \*\*Clients only send the stored secret to loopback URLs.\*\*
\* \*\*Verified engine downloads.\*\* The installer checks each engine archive against a pinned SHA-256 before extracting it.

## Bug fixes

\* Typing the same prompt twice now stores it twice.
\* Cursor prompts are no longer stored twice after the session-end back-fill.
\* Search skips the graph when AGENTMEMORY\_GRAPH\_WEIGHT=0.
\* Memories and vectors saved just before agentmemory stop survive the restart.
\* Ending an unknown session no longer hangs the sessions list.
\* Several agents sharing one daemon no longer lose session or graph updates.
\* Hooks no longer exit before sending their observation on a slow start.
\* The search index is saved continuously and missing observations are re-indexed at boot.
\* Worker shutdown no longer hangs when the engine is already gone.
\* The "Memory elevated" alert no longer fires on a healthy process.
\* The viewer no longer blinks or drops data on a failed refresh.
\* OPENAI\_EMBEDDING\_API\_KEY is honored and takes priority over OPENAI\_API\_KEY.
\* SessionStart context reaches hosts that expect structured hook output.
\*\*August 15, 2026\*\*
Release wave covering recall quality, write-time provenance, keyless graph extraction, connector parity for pi and Codex, a new DeepSeek Harness connector, current provider model defaults, and a viewer clarity pass — plus the foundation fixes that make .env apply everywhere, imports searchable, and consolidation actually run on session stop. Drop-in upgrade.
