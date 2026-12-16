---
title: "Changelog: Added (cont. 5)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added (cont. 5)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-23.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-25.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added (cont. 5).

## Added (cont. 5)

- Native hooks adapter for Droid via ~/.factory/hooks.json, reusing the bundled hook scripts (#1130)
- Native hooks adapter for Antigravity CLI (agy) via a stdin bridge that normalizes agy's hook payloads onto the bundled hook scripts, with an explicit PreToolUse allow decision (#1146, thanks @berthojoris)
- mem::graph::import-graphify and POST /agentmemory/graph/import-graphify: merge graphify's graph.json into the knowledge graph with confidence tags carried over as edge weights (#1136)
- Connector guideline activation for twelve hook-less agents, with every rules-file path verified against the agent's official documentation (#1136)
- Honest memory_forget reporting plus a real lesson delete path (mem::lesson-delete, DELETE-style REST route, MCP tool) (#1132)
- AGENTMEMORY_PROJECT_NAME override in the OpenCode plugin (#1125)
- Provider fetches retry 429/503 honoring Retry-After under a total-elapsed budget capped below the iii invocation timeout (#1136)

## Changed

- Provider default models bumped to current generations. OpenAI gpt-4o-mini → gpt-5.6-luna, Anthropic claude-sonnet-4-20250514 (deprecated upstream, retires 2026-06-15) → claude-sonnet-5, Gemini gemini-2.5-flash → gemini-3.7-flash (current stable Flash), MiniMax MiniMax-M2.7 → MiniMax-M3, OpenRouter anthropic/claude-sonnet-4-20250514 → anthropic/claude-sonnet-5. The premium-model cost warning now also matches OpenAI's Sol flagship tier, and its cheap-alternative hint leads with deepseek/deepseek-v4-flash-0731. Explicit *_MODEL env overrides are unaffected. Embedding defaults are unchanged (text-embedding-3-small, gemini-embedding-001, local MiniLM are all current). README local-model picks refreshed to the Qwen 3 / gpt-oss / DeepSeek R1 generation.
- Local embeddings migrate from @xenova/transformers to @huggingface/transformers v4 with Node 22+ support; CI now tests Node 20, 22, 24, and 26 (#479, #1096)

## Fixed

- MCP protocol version negotiation. The standalone MCP server hardcoded protocolVersion: "2024-11-05" and ignored the client's requested version, so hosts that drop that revision disconnected with -32000 ( [#908](https://github.com/rohitg00/agentmemory/issues/908)). initialize now echoes any supported revision (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05) and answers with the latest supported otherwise.

## Fixed (cont. 1)

- Hybrid ranking on the primary recall path.mem::search (behind memory_recall) now ranks through the full BM25 + vector + graph fusion when the vector index is populated; it was keyword-only while only smart-search got hybrid ranking. Fusion weights normalize per item over the streams that actually ranked it, with an explicit cross-stream agreement bonus, replacing the every-enabled-stream denominator that permanently penalized single-stream hits. Result order is deterministic (score, best rank, id).
- Indexed lesson recall. Lessons get a dedicated in-memory BM25 index built lazily from one KV list and maintained incrementally on save, delete, and decay; recall previously listed and substring-scanned the whole corpus per query. A record cache beside the index takes recall to zero KV round-trips.
- Superseded versions leave recall. Superseded memory versions are removed from the BM25 and vector indexes; the version chain stays in KV for history, but recall no longer returns an outdated fact as if current. mem::remember also finds supersession candidates through the search index (top 50) instead of walking every memory per save, with a full-scan fallback while the index is cold.
- agentId threads through every save path ( [#1159](https://github.com/rohitg00/agentmemory/issues/1159), [#1160](https://github.com/rohitg00/agentmemory/issues/1160), [#1197](https://github.com/rohitg00/agentmemory/issues/1197)). REST /agentmemory/remember forwards agentId instead of dropping it; memoryToObservation() carries the memory's agentId into the search-index shape so saved memories are visible to agent-scoped search; the MCP memory_save schema exposes agentId and the standalone stdio package forwards both agentId and project.
