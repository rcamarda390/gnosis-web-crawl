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
\* An \*\*LLM\*\* writes summaries, consolidates memories, and extracts typed graph relations.
\* An \*\*embedding model\*\* turns text into vectors for semantic search.
A provider key on its own turns nothing on. You choose a provider by name. Put the settings in ~/.agentmemory/.env and restart agentmemory.

## What works without an LLM

| Works with no LLM | Needs a chosen LLM provider |
| - | - |
| Capture through hooks, with zero-LLM synthetic compression | Session summaries |
| Saving and recalling memories (memory\_save, memory\_recall, memory\_smart\_search) | Consolidation into semantic facts and procedures |
| Keyword (BM25) search, plus vector search when an embedding provider is set | Typed graph extraction (also needs GRAPH\_EXTRACTION\_ENABLED=true) |
| The structural graph: files and concepts as nodes, built at session end | LLM observation compression (also needs AGENTMEMORY\_AUTO\_COMPRESS=true) |
| Lessons: save, recall, strengthen, decay | Skill extraction from finished sessions |
| The viewer, export and import, governance, actions | Crystals created by the automatic consolidation run |
| | Scheduled reflection (also needs AGENTMEMORY\_REFLECT=true and AGENTMEMORY\_SLOTS=true) |
GET /agentmemory/status lists the features that are off without an LLM under provider.

## LLM providers

Set AGENTMEMORY\_LLM\_PROVIDER and the key for that provider.
| AGENTMEMORY\_LLM\_PROVIDER | Key | Model variable (default) |
| - | - | - |
| anthropic | ANTHROPIC\_API\_KEY | ANTHROPIC\_MODEL (claude-sonnet-5). ANTHROPIC\_BASE\_URL for a compatible proxy |
| openai | OPENAI\_API\_KEY | OPENAI\_MODEL (gpt-5.6-luna). OPENAI\_BASE\_URL for any OpenAI-compatible server |
| gemini | GEMINI\_API\_KEY, or GOOGLE\_API\_KEY | GEMINI\_MODEL (gemini-3.7-flash) |
| openrouter | OPENROUTER\_API\_KEY | OPENROUTER\_MODEL (anthropic/claude-sonnet-5) |
| minimax | MINIMAX\_API\_KEY | MINIMAX\_MODEL (MiniMax-M3) |
```env ~/.agentmemory/.env theme={"dark"}
AGENTMEMORY\_LLM\_PROVIDER=anthropic
ANTHROPIC\_API\_KEY=sk-ant-your-key
```
The name is case-insensitive. An unknown name, or a known name without its key, keeps LLM features off. Placeholder values such as sk-..., your-key-here, or changeme count as no key.
Two other settings change the route:
\* FALLBACK\_PROVIDERS is a comma-separated list of providers to try after the chosen provider returns an error.
\* AGENTMEMORY\_ALLOW\_AGENT\_SDK=true opts into Claude Agent SDK child sessions. If an LLM provider key is present, choose that provider or explicitly set AGENTMEMORY\_LLM\_PROVIDER=agent-sdk; without a choice neither is used. A key claimed by the embedding provider does not count.
Provider-specific request behavior:
\* \*\*OpenRouter:\*\* When a completion stops at the token limit or returns blank, agentmemory retries once with max(4096, 2 × MAX\_TOKENS) tokens (capped at 16384) within the same deadline; set OPENROUTER\_RETRY\_INCOMPLETE=false to turn this off. Set OPENROUTER\_REASONING\_EFFORT (max, xhigh, high, medium, low, minimal, or none) to send OpenRouter's reasoning: { effort } field.
\* \*\*OpenAI:\*\* Models that reject max\_tokens are retried once with max\_completion\_tokens within the original deadline, and that parameter is then kept.
> [!NOTE]
>

## LLM providers (cont. 1)

> A GitHub Copilot, ChatGPT, or other chat subscription cannot be used as the LLM provider. agentmemory calls a provider through an API key, or through an OpenAI-compatible endpoint that you run. The one exception is AGENTMEMORY\_ALLOW\_AGENT\_SDK=true, which uses a Claude subscription. To connect GitHub Copilot CLI as an agent, see [Copilot CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli.md).
