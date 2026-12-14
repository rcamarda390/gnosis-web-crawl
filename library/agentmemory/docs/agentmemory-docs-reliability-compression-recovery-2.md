---
title: "Recovering failed observation compression: Recovering failed observation compression (continued 2)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/compression-recovery.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Recovering failed observation compression: Recovering failed observation compression (continued 2)."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-compression-recovery.md
---

# Recovering failed observation compression

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/compression-recovery.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Recovering failed observation compression: Recovering failed observation compression (continued 2).

## Recovering failed observation compression (continued 2)

Model input and source retained after success are bounded to 16 KiB per observation and an 8 MiB source allowance per session, subject to transport headroom. truncated: true means the model used only the bounded portion of the evidence. Missing source is reported as source_unavailable and is never counted as recovered. A legacy raw row blocked by a full source allowance can be retried after space is freed. Recovery cannot reconstruct evidence already omitted from stored source. Default synthetic observations without a pending or failed compression state are left alone.

The authenticated REST equivalents are:

- GET /agentmemory/compression?sessionId=SESSION_ID&limit=10
- POST /agentmemory/compression/retry with {"sessionId":"SESSION_ID","limit":10}

Both accept project, agentId, limit and cursor; at least sessionId or project is required. Results contain identifiers, status, safe error codes and counts. They do not return retained source or raw provider errors. A retry result with success: false exits the CLI with status 1. Inspect recovered, items[].outcome and items[].retryable for each batch; source-unavailable or concurrently changed rows are not model successes.

Responses also obey the engine's 60 MiB payload allowance. If unusually large imported identifiers exceed it, REST returns HTTP 413 with a small error. Lower --limit or select one session. Already completed retries are not repeated when you inspect again.
