---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-26.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-28.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed.

## Fixed

- /graph/query and /graph/stats timed out with "Invocation stopped" on large existing corpora ( [#814](https://github.com/rohitg00/agentmemory/issues/814), [PR #816](https://github.com/rohitg00/agentmemory/pull/816)). The v0.9.25 fix from #753 paginated the response but the unbounded kv.list<GraphNode> \+ kv.list<GraphEdge> pair still ran on every call. At 75K+ nodes the response payload exceeded the iii heartbeat budget and the worker was declared dead before the new wall-clock timer could fire. Refactored mem::graph-extract to maintain three side-indexes (graphNameIndex, graphEdgeKey, graphNodeDegree) so every extract path is O(1), never O(n). The hot path now reads exclusively from a precomputed top-degree snapshot updated inline on every extract. Same kv.list bottleneck was also blocking mem::graph-extract on every observation capture, so the fix immediately speeds up the observation pipeline too.
- All data lost on agentmemory stop followed by restart ( [#843](https://github.com/rohitg00/agentmemory/issues/843)). runStop() killed the iii engine first, then the worker. The worker's shutdown handler flushes BM25/vector snapshots and audit rows via indexPersistence.save() -> kv.set() -> state::set, which all routed through an iii engine that was already dead. Stop order inverted: worker first with a bumped 5s SIGTERM grace (gives a large index a real chance to commit), engine second. The "Memories persisted to disk" message now reflects actual disk state.

## Fixed (cont. 1)

- mem::graph-snapshot-rebuild and mem::graph-reset heartbeat-crashed on legacy >25K-node corpora ( [#825](https://github.com/rohitg00/agentmemory/issues/825)). Both endpoints called kv.list up front. At 75K nodes the response payload blocks the event loop in JSON.parse and the iii heartbeat starves before any wall-clock budget timer can fire. mem::graph-snapshot-rebuild now refuses pre-flight when no prior snapshot exists, returning { legacyCorpus: true } with operator guidance unless an explicit force: true flag is set. mem::graph-reset no longer enumerates anything: it writes an empty snapshot stamped with resetAt and returns. Legacy rows stay as on-disk orphans but post-reset mem::graph-extract calls compare each name-index hit's createdAt against resetAt, so older rows are treated as not-found and a fresh node is written instead of silently reconnecting to a pre-reset orphan.
- Multi-instance port collisions on one host ( [#750](https://github.com/rohitg00/agentmemory/issues/750), [PR #815](https://github.com/rohitg00/agentmemory/pull/815)). --port N only relocated REST + viewer; streams (3112) and iii engine (49134) stayed hardcoded so a second daemon collided on those WS ports regardless of --port. loadConfig() now derives streams = REST+1 and engine = REST+46023 (so the canonical 3111 → 3112/49134 default is unchanged, and --port 3211 → 3212/49234). New --instance N shortcut picks a 100-port block: --instance 1 → 3211/3212/3213/49234. Per-port env overrides (III_STREAM_PORT, III_ENGINE_PORT, III_ENGINE_URL) still win.

## Fixed (cont. 2)

- iii console install pulled latest engine instead of the pinned v0.11.2 (audit). III_CONSOLE_INSTALL_CMD ran curl -fsSL https://install.iii.dev/iii/main/install.sh | sh with no version pin. A fresh first-run prompt could install a console build that talks a different protocol than the engine agentmemory pins. The install script reads a VERSION env var (engine_version="${VERSION:-}" in install.sh), so the command now passes VERSION=${IIPINNED_VERSION}. Render path is platform-aware too: Windows users get a PowerShell-friendly hint instead of a POSIX command they can't run. Mismatch error text updated from "reinstall the latest binary" to reference the pinned version explicitly.
