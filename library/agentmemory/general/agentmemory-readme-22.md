---
title: "agentmemory README: Local models (Ollama / LM Studio / vLLM) (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Local models (Ollama / LM Studio / vLLM) (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-21.md
  - by-subject/agentmemory/general/agentmemory-readme-23.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Local models (Ollama / LM Studio / vLLM) (cont. 1).

## Local models (Ollama / LM Studio / vLLM) (cont. 1)

Qwen 3 models think by default and can burn the whole token budget on reasoning before any output. Set AGENTMEMORY_LLM_NOTHINK=1 to append /no_think to graph-extraction prompts, and raise MAX_TOKENS (16384 works) if extractions come back empty.

Reasoning-class models (o1-style with <think> blocks) can return empty content with a reasoning field your local server may not surface. If extractions come back blank, switch to a non-reasoning model first. The OPENAI_REASONING_EFFORT=none env can also disable thinking on Ollama Cloud thinking models that mirror the OpenAI reasoning schema.

Local embeddings ship as an optional dependency but are not enabled by default. Set EMBEDDING_PROVIDER=local to opt into Xenova/all-MiniLM-L6-v2 (384-dim). The first embedding request downloads the model; inference is on-device afterward. Without that setting or a remote embedding key, vectors stay disabled, mem::search uses BM25, and smart-search can still add existing graph matches.

## Cost-aware model selection

Start keyless for capture and keyword recall. Enable EMBEDDING_PROVIDER=local for on-device semantic search after the initial model download. LLM-written compression requires a provider and AGENTMEMORY_AUTO_COMPRESS=true; it can make a request for each captured observation, so check your provider's current pricing before enabling it.

The viewer and agentmemory status show the active providers. Local OpenAI-compatible servers work with the same configuration shape as hosted providers.

## Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE)

In multi-agent setups where several roles share one agentmemory server (architect / developer / reviewer / researcher / support-agent), AGENT_ID tags every write with the role that made it. AGENTMEMORY_AGENT_SCOPE controls whether recall filters by that tag.

```env
TEAM_ID=company
USER_ID=engineering-team
AGENT_ID=architect
AGENTMEMORY_AGENT_SCOPE=isolated  # optional; default "shared"
```

Two modes:

| Mode | Tag writes | Filter recall | When to use |
|------|------------|---------------|-------------|
| shared (default) | yes | no | Cross-agent context with audit trail. Architect can see what developer noted, but every row records who said it. |
| isolated | yes | yes | Strict separation. Architect never sees developer's observations / memories / sessions. |

What gets tagged when AGENT_ID is set: Session.agentId, RawObservation.agentId, CompressedObservation.agentId, Memory.agentId. The role flows from api::session::start → mem::observe → mem::compress → KV.

GET /agentmemory/sessions also filters by time with startedAfter, startedBefore, endedAfter and endedBefore (ISO 8601, for example 2026-10-09 or 2026-10-09T12:00:00Z; a value without a zone is read as UTC, and a + in an offset must be URL-encoded as %2B; after is inclusive, before is exclusive). Sessions with no value for the filtered field are excluded, and an invalid timestamp returns 400.

What gets filtered in isolated mode: mem::smart-search, /agentmemory/memories, /agentmemory/observations, /agentmemory/sessions. Each endpoint accepts ?agentId=<role> to override per-request, and ?agentId=* to opt out of the env scope entirely. /memories also accepts ?includeOrphans=true to surface pre-AGENT_ID memories whose agentId is undefined.

## Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE) (cont. 1)

Per-call override at the SDK / REST layer: every mutating endpoint (/session/start, /remember) accepts an agentId field in the request body that wins over the env. Useful for runtimes routing many roles through one server process. The MCP memory_save tool exposes the same agentId field, the standalone stdio server forwards both agentId and project, and saved memories carry agentId into the search index, so agent-scoped search covers memories as well as observations.

When AGENT_ID is unset, memory remains unscoped (legacy behavior, no tags, no filters).
