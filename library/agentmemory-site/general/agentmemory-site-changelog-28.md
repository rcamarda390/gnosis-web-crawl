---
title: "Changelog: Docs"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Docs."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-27.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-29.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Docs.

## Docs

- Corrected coding-agent-life-v1 P@5 numbers in the published scorecard ( [#796](https://github.com/rohitg00/agentmemory/issues/796), [PR #805](https://github.com/rohitg00/agentmemory/pull/805)). The original scorecard reported P@5 = 0.578 / 0.267, generated before [PR #562](https://github.com/rohitg00/agentmemory/pull/562) changed the P@K denominator from topK.length to k. On the current formula those numbers are mathematically impossible (math ceiling at K=5 on this corpus is 0.240). Re-scored on v0.9.26: hybrid 0.240 / R@5 1.000, grep 0.227 / R@5 0.967. Reframed lift as recall + temporal not aggregate precision; aggregate P@5 saturates on a small / single-gold corpus and can't differentiate top-tier adapters.
- README refresh ( [PR #807](https://github.com/rohitg00/agentmemory/pull/807)). Stats line bumped to 174 files / 1,390+ tests / 258 functions. Corrected hero P@5 numbers. "New in vX.Y.Z" callout block removed since that pattern went stale every release; latest release notes link points at CHANGELOG.md.
- import-jsonl users warned about Claude Code's cleanupPeriodDays. Default 30-day auto-deletion of ~/.claude/projects/*.jsonl doesn't affect hook-wired installs (each turn lands in iii state while the session is live), but fresh installs on months-old Claude Code histories silently lost anything older than 30 days. README now flags this with three workarounds: cron the import, raise cleanupPeriodDays, or wire hooks.

## Added

- POST /agentmemory/graph/snapshot-rebuild — pays the full enumeration cost once on corpora ≤ 25K nodes, persists a top-degree subgraph + aggregate counts, refuses with { success: false, tooLarge: true, totalNodes, ceiling } above the safe ceiling instead of killing the worker. Strict force: true boolean check bypasses the legacy-corpus pre-flight refusal.
- POST /agentmemory/graph/reset — clean-restart escape hatch for legacy corpora. Enumeration-free: writes empty snapshot with resetAt epoch marker. Future extracts treat any pre-resetAt row as orphan via createdAt comparison.
- --instance N CLI flag — multi-daemon convenience. Picks a 100-port block off the 3111 base. Max N=50.
- GraphSnapshot.topDegrees — synchronous degree lookup keyed by nodeId so re-ranking after edge writes runs sync over numbers instead of async kv.get inside the sort comparator.
- GraphSnapshot.resetAt — ISO timestamp set by mem::graph-reset. Drives post-reset orphan detection in extract.
- GraphQueryResult.fromSnapshot \+ GraphQueryResult.warning — response fields the viewer can use to surface "served from cache" or "rebuild needed" banners instead of opaque 500s.

## Changed

- REST endpoint count: 126 → 128. POST /agentmemory/graph/snapshot-rebuild and POST /agentmemory/graph/reset added.
- mem::graph-stats now reads exclusively from the snapshot. Returns { ..., fromSnapshot, warning } envelope when snapshot is absent; never returns a 500.
- mem::graph-query empty-body / nodeType-only path reads exclusively from the snapshot. startNodeId / query paths keep the live enumeration behind a 6s budget with snapshot-backed fallback on rejection.
- mem::search over-fetch triggers when agentId filtering is active (not just project/cwd). Without it, isolated-mode pages were silently underfilled when same-agent matches ranked below cross-agent ones.

## Known limitations

- mem::graph-query BFS (startNodeId) and text-search (query) paths still call kv.list and degrade past ~25K nodes on fresh corpora ( [#828](https://github.com/rohitg00/agentmemory/issues/828)). The hot path stays safe (snapshot-only). A per-node adjacency index is the right next fix; deferred to the structured graph migration milestone ( [#309](https://github.com/rohitg00/agentmemory/issues/309)).
- /agentmemory:forget skill still calls memory_governance_delete which only touches KV.memories and never observations ( [#833](https://github.com/rohitg00/agentmemory/issues/833)). Skill rewrite + new memory_forget MCP tool tracked separately.
- crypto.randomUUID() global-only on Node <19 ( [#715](https://github.com/rohitg00/agentmemory/issues/715)). Drop-in import fix tracked.
