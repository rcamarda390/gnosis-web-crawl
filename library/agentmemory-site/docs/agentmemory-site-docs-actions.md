---
title: "Actions"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/actions.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Actions."
relates_to:
---

# Actions

> Source: https://www.agent-memory.dev/docs/actions.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Actions.

> Work items, dependencies, and the frontier
Actions are typed work items agents create, block, and complete. They form a dependency graph, so an agent can always ask what is actionable right now instead of re-deriving a plan.
agentmemory does not create actions from a session. An agent creates them when it calls the tool, or when you ask it to. Create with memory\_action\_create or POST /agentmemory/actions; update with memory\_action\_update. Statuses: pending, active, done, blocked, cancelled. An action with an unsatisfied requires edge starts blocked; setting a dependency to done flips its dependents back to pending.

## Edges

| Type | Meaning |
| - | - |
| requires | Source cannot start until target is done |
| unlocks | Completing source unblocks target |
| spawned\_by | Source was created while working on target |
| gated\_by | Source waits on an external checkpoint or sentinel |
| conflicts\_with | Source and target should not run at once |
Edges are validated at create time (actions/edges adds them later); an unknown type or missing target is rejected.

## Frontier

memory\_frontier (GET /agentmemory/frontier) returns every action with no unsatisfied requires edge, excluding done and cancelled, ranked by priority and urgency and annotated with lease conflicts. memory\_next (GET /agentmemory/next) collapses that to the single highest-scoring action; active actions get a score bonus so in-flight work wins ties.

## Coordination around actions

| Primitive | What it does | Invoke |
| - | - | - |
| Leases | Exclusive claim on an action so two agents never work the same item. Default 10 minutes, max 1 hour | memory\_lease, leases/acquire\|release\|renew |
| Routines | Frozen multi-step workflows instantiated into actions with their dependencies | memory\_routine\_run, routines/\* |
| Signals | Typed agent-to-agent messages (info, request, response, alert, handoff) with threading and TTL expiry | memory\_signal\_send, memory\_signal\_read, signals/\* |
| Checkpoints | External gates (ci, approval, deploy, external, timer) that hold gated\_by actions until resolved | memory\_checkpoint, checkpoints/\* |
| Sentinels | Event-driven watchers (webhook, timer, threshold, pattern, approval) that auto-unblock gated actions when triggered | memory\_sentinel\_create, memory\_sentinel\_trigger, sentinels/\* |
| Sketches | Ephemeral action graphs for exploration that auto-expire after a TTL; promote to real actions or discard | memory\_sketch\_create, memory\_sketch\_promote, sketches/\* |
| Facets | dimension:value tags on actions, memories, and observations, queryable with AND/OR logic | memory\_facet\_tag, memory\_facet\_query, facets/\* |
memory\_diagnose checks all of these subsystems for stuck, orphaned, or inconsistent state; memory\_heal fixes what is fixable (stale leases, stuck actions, orphaned data).
Completed chains are compressed into [crystals](by-subject/agentmemory-site/docs/agentmemory-site-docs-crystals-and-replay.md).
