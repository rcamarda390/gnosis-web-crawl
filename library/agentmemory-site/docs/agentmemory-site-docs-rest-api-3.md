---
title: "REST API: Changed response shapes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/rest-api.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use REST API: Changed response shapes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api-2.md
---

# REST API

> Source: https://www.agent-memory.dev/docs/rest-api.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use REST API: Changed response shapes.

## Changed response shapes

\* \*\*GET /agentmemory/status\*\* reports the configured engine pin as service.enginePinnedVersion, replacing engineVersion; this is not a probe of a remote engine.
\* \*\*Deletion counts only real deletions.\*\* forget, governance/memories, and governance/bulk-delete return absent ids in notFound and failed deletes in failed and failures, with success: false when anything failed. governance/bulk-delete refuses an empty filter and unsupported keys on both the dry run and the live call.
\* \*\*GET /agentmemory/audit\*\* returns { entries, legacyFrozen, legacyFrozenBytes } instead of a bare list.
\* \*\*GET /agentmemory/memories\*\* returns newest first and adds nextCursor, plus search and facets when requested.
\* \*\*GET /agentmemory/export\*\* returns 413 with { oversized, bytes, limitBytes, stoppedAt } instead of 200 when the export is too large.
\* \*\*POST /agentmemory/session/end\*\* on an unknown, malformed, or already-completed session returns 200 with ended: false and writes nothing.
\* \*\*POST /agentmemory/patterns\*\* reads the 50 most recent sessions by default (limit, max 500) and stops after 5,000 observations.
\* \*\*POST /agentmemory/consolidate-pipeline\*\* decay applies at most once per decay period; results.decay reports { scanned, written } per tier.
\* \*\*POST /agentmemory/lessons\*\* accepts sourceIds.
\* \*\*GET /agentmemory/status\*\* returns index.vectorBackfillReason when the vector backfill is paused.
\* \*\*POST /agentmemory/metrics/reset\*\* clears the function counters. Pass functionId to clear one function.
\* \*\*POST /agentmemory/graph/import-graphify\*\* returns truncated, limits, droppedNodes, and droppedEdges when the graph is larger than the import limits.
\* \*\*POST /agentmemory/evolve\*\* returns 409, 400, and 404 for conflicting, invalid, and missing input, instead of always succeeding.

## Changed response shapes (cont. 1)

\* \*\*POST /agentmemory/search\*\* returns graph\_skipped: true and \*\*POST /agentmemory/smart-search\*\* returns graphSkipped: true when AGENTMEMORY\_GRAPH\_BUDGET\_MS runs out.
\* \*\*POST /agentmemory/consolidate\*\* accepts only project (non-empty string) and minObservations (positive integer), returns 400 for other values, and returns 500 with the message on run failure.
\* \*\*GET /agentmemory/graph/query\*\* and \*\*GET /agentmemory/graph/stats\*\* return 500 with the real error on a timeout or state error; only a missing graph function returns 503 Knowledge graph not enabled.
