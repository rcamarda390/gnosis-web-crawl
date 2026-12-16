---
title: "Configuration: Search tuning"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Search tuning."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-3.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-5.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Search tuning.

## Search tuning

| Variable | Effect |
| - | - |
| BM25_WEIGHT | Hybrid search weight for the BM25 leg (0.4) |
| VECTOR_WEIGHT | Hybrid search weight for the vector leg (0.6) |
| AGENTMEMORY_GRAPH_WEIGHT | Weight of graph matches in hybrid recall (0.3); 0 skips graph retrieval |
| AGENTMEMORY_GRAPH_BUDGET_MS | Time budget for optional graph enrichment per search request, in whole milliseconds (500; accepted range 100–10,000). When exhausted, mem::search returns graph_skipped: true and mem::smart-search returns graphSkipped: true. Forwarded by Compose, docker-compose.yml, Coolify, and worker-compose.yaml |
| TOKEN_BUDGET | Max tokens injected via mem::context per session (2000) |
| MAX_OBS_PER_SESSION | Per-session observation cap (500). At the cap, the lowest-value observations of that session are evicted to make room for new ones. 0 means no cap |
| SUMMARIZE_CHUNK_SIZE | Sessions larger than this are chunked and map-reduced during summarize (400) |
| SUMMARIZE_CHUNK_CONCURRENCY | Parallel chunk LLM calls during chunked summarize (6) |

## Behavior flags

| Variable | Effect |
| - | - |
| AGENTMEMORY_AUTO_COMPRESS=true | Enable LLM-written observation compression; requires an active LLM provider, including the opt-in Agent SDK. Defaults to synthetic compression otherwise |
| AGENTMEMORY_INJECT_CONTEXT=true | Enable context injection from Claude-style session-start, pre-tool, and pre-compact hooks. The agent environment takes precedence over the installer setting in ~/.agentmemory/.env. Unset in both places means off |
| AGENTMEMORY_ENRICH_TIMEOUT_MS | PreToolUse file-context lookup timeout in milliseconds (2000); set in the hook environment |
| CONSOLIDATION_ENABLED=true | Run the 4-tier consolidation pipeline; enabled automatically with an LLM provider unless explicitly disabled |
| CONSOLIDATION_DECAY_DAYS | Age in days after which non-reinforced memories decay during consolidation (30) |
| GRAPH_EXTRACTION_ENABLED=true | Enable typed graph relations with an active LLM provider. The structural pass can use compressed observations at session end without this flag or an LLM |
| GRAPH_EXTRACTION_BATCH_SIZE | Memories per graph-extraction batch (10) |
| AGENTMEMORY_LLM_NOTHINK=1 | Ask local reasoning models to skip their hidden thinking pass during graph extraction; faster, slight quality tradeoff |
| AGENTMEMORY_REFLECT=true | Enable scheduled reflection; requires AGENTMEMORY_SLOTS=true and an LLM provider |
| AGENTMEMORY_DROP_STALE_INDEX=true | Drop the on-disk BM25 and vector index on startup if the dimension guard fires |
| AGENTMEMORY_IMAGE_EMBEDDINGS=true | Enable image embeddings when an image provider is present (experimental) |

Pi and OMP perform native recall independently of this hook flag. In their launch environment, AGENTMEMORY_INJECT_CONTEXT=1 enables optional file-context enrichment; see [Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md) and [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md).
