---
title: "Governance"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/governance.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Governance."
relates_to:
---

# Governance

> Source: https://www.agent-memory.dev/docs/governance.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance.

> Deletion, decay, and the audit trail
Every delete, share, import, and sweep writes an audit entry. memory\_audit (GET /agentmemory/audit) queries the trail.

## Explicit deletion

| Surface | What it does |
| - | - |
| POST /agentmemory/forget | Delete one memory by id, specific observations, or a whole session; removes search index entries and image references with it |
| memory\_governance\_delete / governance/memories | Delete specific memory ids with a reason recorded in the audit trail |
| governance/bulk-delete | Filtered bulk delete by type, date range, project, or strength below a threshold. A non-dry-run requires at least one filter and refuses an unsupported filter key; dryRun: true returns the candidate ids without deleting |
All three count only records actually deleted. The response carries deleted, notFound (ids that didn't exist), failed and, when anything failed, a failures array of {id, error}; success is false whenever failed is greater than zero. governance/bulk-delete refuses to run with no filter at all, on both the dry run and the live call.

## Audit trail

The audit log is stored in monthly scopes (mem:audit:YYYY-MM), read newest month first. GET /agentmemory/audit and memory\_audit return { entries, legacyFrozen, legacyFrozenBytes }: entries is the matching rows, and legacyFrozen is true when the pre-migration log was too large or unreadable to fold in, with legacyFrozenBytes reporting its size. AGENTMEMORY\_AUDIT\_RETENTION\_MONTHS drops month scopes older than N months (0, the default, keeps all of them); AGENTMEMORY\_AUDIT\_INDEX\_PERSIST (off by default) records index migration and cleanup rows for debugging; AGENTMEMORY\_AUDIT\_MIGRATE\_MAX\_BYTES (default 32 MiB) bounds the one-time migration of the legacy log into monthly scopes.

## Automatic sweeps

All sweeps run inside the daemon; each is a plain function you can also trigger manually with dryRun.
| Sweep | Default cadence | What it does |
| - | - | - |
| Auto-forget | Hourly (AUTO\_FORGET\_INTERVAL\_MS), disable with AUTO\_FORGET\_ENABLED=false | Deletes memories whose forgetAfter TTL has passed, flags near-duplicate contradictions (similarity above 0.9), prunes low-value observations |
| Lesson decay | Every 24h, disable with LESSON\_DECAY\_ENABLED=false | Applies each lesson's decay rate per week since last reinforcement, floors confidence at 0.05, and soft-deletes lessons that reach 0.1 with zero reinforcements |
| Insight decay | Every 24h, disable with INSIGHT\_DECAY\_ENABLED=false | Same decay treatment for synthesized insights |
| Consolidation | Every 2h (CONSOLIDATION\_INTERVAL\_MS), only when CONSOLIDATION\_ENABLED=true | Runs the 4-tier pipeline; memories older than CONSOLIDATION\_DECAY\_DAYS without reinforcement decay |
| Stale session sweep | Hourly, disable with AGENTMEMORY\_SESSION\_SWEEP\_ENABLED=false | Marks sessions left active past AGENTMEMORY\_SESSION\_SWEEP\_STALE\_HOURS (default 24) as abandoned. Deletes nothing; new activity on the session clears it back to active |

## Eviction and retention scoring

POST /agentmemory/evict runs the eviction pass: stale sessions without summaries, low-importance observations, per-session caps, expired and superseded memories. dryRun counts without deleting.
The worker functions mem::retention-score and mem::retention-evict score every memory from type weight, confidence, and access count, bucket the scores into tiers, and evict the lowest-scoring records below a threshold, capped at maxEvict (default 50, max 1000), with dryRun support.

## TTL on save

A memory saved with forgetAfter expires at that timestamp; the auto-forget sweep enforces it. Deletions triggered this way are audited like manual ones.
