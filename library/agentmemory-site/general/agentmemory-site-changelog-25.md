---
title: "Changelog: Fixed (cont. 2)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-24.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-26.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed (cont. 2).

## Fixed (cont. 2)

- Per-session project attribution in the OpenCode plugin ( [#1188](https://github.com/rohitg00/agentmemory/issues/1188)). Project and cwd resolve from each session's own directory at session.created (pruned on session end) instead of module-level state that filed every session in a multi-directory OpenCode process under whichever repo loaded the plugin first.
- Prompt dedup no longer swallows prompts ( [#1173](https://github.com/rohitg00/agentmemory/issues/1173)). Hooks hash the payload when tool_input is absent, so prompt\_submit, notification, and lifecycle events dedup on content instead of collapsing onto one shared key that silently dropped every prompt after the first in a TTL window.
- Stop hook no longer summarizes twice ( [#1203](https://github.com/rohitg00/agentmemory/issues/1203)). The direct /agentmemory/summarize POST is gone; /session/end already fans out event::session::stopped, which runs mem::summarize.
- Safe Docker-mode stop ( [#1151](https://github.com/rohitg00/agentmemory/issues/1151)). The CLI refuses to adopt or signal Docker/VM port holders (com.docker.backend, vpnkit, colima) as the native engine unless --force; Docker-mode teardown is scoped to agentmemory's own compose services instead of an unscoped down; the native worker is reaped before Docker teardown instead of deleting worker.pid with the process still running.
- Viewer live stream and freshness. The stream WebSocket target resolves from /agentmemory/livez (new streamsPort field) instead of viewerPort-1 arithmetic, which pointed at the wrong server whenever the viewer bound a fallback port and silently degraded live updates to polling. Tab data refetches on entry (with a freshness gate), so a memory saved by the agent appears without a hard reload.
- Hermetic tests ( [#1178](https://github.com/rohitg00/agentmemory/issues/1178)). HOME/USERPROFILE are isolated for the whole vitest run so suites stop reading the developer's real ~/.agentmemory/.env.

## Fixed (cont. 3)

- Boot hydrates ~/.agentmemory/.env into process.env, closing the class of "env var in .env is ignored" bugs (#1136)
- Imported and replayed observations are indexed into BM25 and the vector index, so imports are searchable (#1072, via #1136)
- Snapshot timer actually runs, non-positive intervals clamp to the default, and snapshot creation is serialized across timer, REST, and MCP (#1006, via #1136)
- CJK-aware dedup with NFC normalization and an exact-match fallback for short memories (#1021, via #1136)
- OpenRouter embeddings no longer hardcode 1536 dimensions (#1002, via #1136)
- Viewer decodes multibyte request bodies correctly (#930, via #1136)
- Session-stop consolidation is debounced and no longer double-fires from the client hook; eviction recovery is bounded to one consolidation pass (#1087, #1131 class, via #1136)
- /agentmemory/sessions no longer deadlocks on large session counts (#1100, via #1136)
- Filesystem watcher validates roots before fs.watch, fixing Node 24/26 on Linux (#1136)
- GET /agentmemory/export and /agentmemory/mesh/export refuse an over-frame response instead of shipping it: a payload past the engine 16 MiB transport frame used to drop the worker and 404 every endpoint for ~1s. They now fail that one request (413 for mesh, an oversized error for export) with a hint to narrow the range, keeping the daemon up (#1142, #890). Full pagination of the non-session collections is a follow-up.
- Claude bridge writes MEMORY.md under the memory/ subdirectory Claude Code actually reads (#1134)
- Hook project-resolution tests no longer depend on the checkout directory name (#1137, #1138)
