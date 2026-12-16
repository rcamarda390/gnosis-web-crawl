---
title: "Models"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/models.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Models."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-models-2.md
---

# Models

> Source: https://www.agent-memory.dev/docs/models.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Models.

> The LLM and embedding providers agentmemory supports, local model options, and which features need an LLM.

agentmemory uses two kinds of model. Both are optional, and both are off until you choose a provider.

* An LLM writes summaries, consolidates memories, and extracts typed graph relations.
* An embedding model turns text into vectors for semantic search.

A provider key on its own turns nothing on. You choose a provider by name. Put the settings in ~/.agentmemory/.env and restart agentmemory.

## What works without an LLM

| Works with no LLM | Needs a chosen LLM provider |
| - | - |
| Capture through hooks, with zero-LLM synthetic compression | Session summaries |
| Saving and recalling memories (memory_save, memory_recall, memory_smart_search) | Consolidation into semantic facts and procedures |
| Keyword (BM25) search, plus vector search when an embedding provider is set | Typed graph extraction (also needs GRAPH_EXTRACTION_ENABLED=true) |
| The structural graph: files and concepts as nodes, built at session end | LLM observation compression (also needs AGENTMEMORY_AUTO_COMPRESS=true) |
| Lessons: save, recall, strengthen, decay | Skill extraction from finished sessions |
| The viewer, export and import, governance, actions | Crystals created by the automatic consolidation run |
| | Scheduled reflection (also needs AGENTMEMORY_REFLECT=true and AGENTMEMORY_SLOTS=true) |

GET /agentmemory/status lists the features that are off without an LLM under provider.

## LLM providers

Set AGENTMEMORY_LLM_PROVIDER and the key for that provider.

| AGENTMEMORY_LLM_PROVIDER | Key | Model variable (default) |
| - | - | - |
| anthropic | ANTHROPIC_API_KEY | ANTHROPIC_MODEL (claude-sonnet-5). ANTHROPIC_BASE_URL for a compatible proxy |
| openai | OPENAI_API_KEY | OPENAI_MODEL (gpt-5.6-luna). OPENAI_BASE_URL for any OpenAI-compatible server |
| gemini | GEMINI_API_KEY, or GOOGLE_API_KEY | GEMINI_MODEL (gemini-3.7-flash) |
| openrouter | OPENROUTER_API_KEY | OPENROUTER_MODEL (anthropic/claude-sonnet-5) |
| minimax | MINIMAX_API_KEY | MINIMAX_MODEL (MiniMax-M3) |

```env ~/.agentmemory/.env theme={"dark"}
AGENTMEMORY_LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-your-key
```

The name is case-insensitive. An unknown name, or a known name without its key, keeps LLM features off. Placeholder values such as sk-..., your-key-here, or changeme count as no key.

Two other settings change the route:

* FALLBACK_PROVIDERS is a comma-separated list of providers to try after the chosen provider returns an error.
* AGENTMEMORY_ALLOW_AGENT_SDK=true opts into Claude Agent SDK child sessions. If an LLM provider key is present, choose that provider or explicitly set AGENTMEMORY_LLM_PROVIDER=agent-sdk; without a choice neither is used. A key claimed by the embedding provider does not count.

Provider-specific request behavior:

* OpenRouter: When a completion stops at the token limit or returns blank, agentmemory retries once with max(4096, 2 × MAX_TOKENS) tokens (capped at 16384) within the same deadline; set OPENROUTER_RETRY_INCOMPLETE=false to turn this off. Set OPENROUTER_REASONING_EFFORT (max, xhigh, high, medium, low, minimal, or none) to send OpenRouter's reasoning: { effort } field.
* OpenAI: Models that reject max_tokens are retried once with max_completion_tokens within the original deadline, and that parameter is then kept.

## LLM providers (cont. 1)

> [!NOTE]
>
> A GitHub Copilot, ChatGPT, or other chat subscription cannot be used as the LLM provider. agentmemory calls a provider through an API key, or through an OpenAI-compatible endpoint that you run. The one exception is AGENTMEMORY_ALLOW_AGENT_SDK=true, which uses a Claude subscription. To connect GitHub Copilot CLI as an agent, see [Copilot CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli.md).
