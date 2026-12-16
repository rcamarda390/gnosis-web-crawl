---
title: "agentmemory changelog and release notes: Bug fixes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Bug fixes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-14.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-16.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Bug fixes.

## Bug fixes

* Mobile install-box no longer overflows on the landing site. The install snippet on narrow viewports stays inside its card instead of pushing horizontal scroll onto the whole page.

* Compare table reads live meta. The landing-site comparison table now pulls counts from the generated meta snapshot instead of stale hardcoded numbers, and the mobile view scrolls as a focusable region so keyboard users can reach every column.

* Viewer live stream reaches "live" on fallback ports. The stream WebSocket target now resolves from /agentmemory/livez (new streamsPort field) instead of viewerPort-1 arithmetic, which pointed at the wrong server whenever the viewer bound a fallback port and silently degraded live updates to polling.

* Viewer tab data refreshes on entry. A memory saved by the agent now appears without a hard browser reload. Loading placeholders only render on first load so background refreshes don't flash.

* Prompt dedup no longer swallows prompts. Hooks hash the payload when tool_input is absent, so prompt_submit, notification, and lifecycle events dedup on content instead of collapsing onto one shared key that dropped every prompt after the first in a TTL window.

* Stop hook no longer summarizes twice. The direct /agentmemory/summarize call is gone; /session/end already fans out event::session::stopped which runs summarization.

* Safe Docker-mode stop. The CLI now refuses to adopt or signal Docker/VM port holders (com.docker.backend, vpnkit, colima) as the native engine unless --force. Docker-mode teardown is scoped to agentmemory's own compose services instead of an unscoped down. The native worker is reaped before Docker teardown.

* memory_forget reports honestly. Calling memory_forget with a nonexistent id (including lesson ids) now returns { success: true, deleted: 0 } and skips the audit row instead of falsely claiming a delete.

* New lesson_delete. Soft-deletes a lesson so read paths skip it; re-saving the same content creates a fresh lesson.

## Bug fixes (cont. 1)

* Claude memory bridge. Restored the memory/ subdirectory in the MEMORY.md path so Claude Code 2.x actually reads what the bridge writes.

* Env hydration at boot. ~/.agentmemory/.env is hydrated into process.env at startup so every module sees the same configuration.

* Consolidation lifecycle. Consolidation fires on session stop, the per-turn stop hook is debounced, keyless installs are gated, and the client-side double-fire is gone.

* Snapshots. The periodic snapshot timer is wired, non-positive intervals are clamped, and a reentrancy guard prevents overlapping runs.

* Search indexing on import and replay. Export-import and JSONL replay populate BM25 and vector indexes through a shared code path, so imported memories are searchable immediately.

* Viewer multibyte payloads. The viewer buffers request bodies before decoding, fixing corruption of multibyte UTF-8 characters.

* OpenRouter embeddings. Embedding dimensions are resolved from the model instead of being hardcoded to 1536.

* Filesystem watcher. Missing watch roots fail deterministically on Node 24+ instead of silently no-oping.

* Windows replay paths. JSONL replay handles paths recorded on Windows.

* /agentmemory/export refuses oversized responses. Payloads past the 16 MiB transport frame used to drop the worker. Export now returns an oversized error (mesh returns 413) with a hint to narrow the range, keeping the daemon up.

* OpenCode file enrichment matches lowercase tool names. The previous capitalized set never matched.

## Upgrade notes

* ~/.agentmemory/.env values that were silently ignored by most modules now take effect on boot. Review the file for stale entries from past experiments before upgrading.
* Installs with an LLM key now run consolidation and crystallization on session stop (previously they never fired), debounced to once per 5 minutes via AGENTMEMORY_CONSOLIDATION_COOLDOWN_MS.
* Local embeddings re-download once after the @huggingface/transformers migration (different model cache directory). Model IDs are unchanged.

July 19, 2026

Patch release hardening the hook runner and closing a cross-agent context leak. Drop-in upgrade.
