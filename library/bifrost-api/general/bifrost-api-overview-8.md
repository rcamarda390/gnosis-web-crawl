---
title: "Bifrost API overview: RecalculateCostResponse"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview: RecalculateCostResponse."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview.md
  - by-subject/bifrost-api/general/bifrost-api-overview-7.md
  - by-subject/bifrost-api/general/bifrost-api-overview-9.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview: RecalculateCostResponse.

## RecalculateCostResponse

Recalculate cost job status

- id: string. Background job ID
- status: string. Current job status. One of: pending, running, completed, failed, cancelled, idle
- total: integer (int64). Total matching logs queued for recalculation
- processed: integer (int64). Logs processed so far
- updated: integer (int64). Logs updated with new costs
- skipped: integer (int64). Logs skipped during processing
- unpriceable: integer (int64). Subset of skipped logs whose pricing inputs could not be recovered, so their existing cost was left unchanged.
- message: string. Optional progress message
- last_error: string. Last error encountered by the job
- started_at: string (date-time). Job start time
- updated_at: string (date-time). Last status update time

## WarpBackfillStatus

- id: string
- status: string, required. One of: idle, pending, running, completed, failed, cancelled
- start_time: string (date-time)
- end_time: string (date-time)
- total: integer (int64), required
- scanned: integer (int64), required
- indexed: integer (int64), required
- skipped: integer (int64), required
- failed: integer (int64), required
- embedding_tokens: integer (int64). Tokens consumed by the job's embedding calls so far, across resumes of the same checkpoint.
- embedding_cost: number (double). USD cost of the job's embedding calls so far, across resumes of the same checkpoint. Omitted when the deployment has no model catalog to price it.
- last_error: string
- message: string
- created_at: string (date-time)
- started_at: string (date-time)
- completed_at: string (date-time)

## WarpUnavailable

The 503 body. reason exists because the causes need different treatment in the dashboard, and a client would otherwise have to pattern-match the message, which breaks silently the first time it is reworded. - not_configured: fixable by the operator. Stay visible and link to Warp's settings page. - no_log_store: the deployment persists no logs, so Warp has nothing to read and there is no in-panel remedy. Hide the launcher. - no_vector_store: logs exist but no vector store is connected, so semantic search specifically is unavailable. Everything else Warp does still works, so this is a degraded state rather than an absent one - do not hide the launcher for it.

- reason: string, required. One of: not_configured, no_log_store, no_vector_store
- message: string, required
