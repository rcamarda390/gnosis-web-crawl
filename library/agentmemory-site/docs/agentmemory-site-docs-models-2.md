---
title: "Models: Local LLMs"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/models.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Models: Local LLMs."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md
---

# Models

> Source: https://www.agent-memory.dev/docs/models.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Models: Local LLMs.

## Local LLMs

Ollama, LM Studio, vLLM, and other servers with an OpenAI-compatible /v1/chat/completions endpoint work through the openai provider:

```env ~/.agentmemory/.env theme={"dark"}
AGENTMEMORY_LLM_PROVIDER=openai
OPENAI_BASE_URL=http://localhost:11434/v1
OPENAI_API_KEY=local
OPENAI_MODEL=qwen3:8b
```

For an http:// base URL, any non-empty OPENAI_API_KEY counts as a key. Local servers ignore it. The [Fully local recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-fully-local.md) has the full setup for Ollama and LM Studio.

## Embedding providers

Set EMBEDDING_PROVIDER. Without it, search uses BM25 and can also use a ready graph index.

| EMBEDDING_PROVIDER | Key | Notes |
| - | - | - |
| local | None | Xenova/all-MiniLM-L6-v2, 384 dimensions, on your machine. The first request downloads the model |
| openai | OPENAI_API_KEY, or OPENAI_EMBEDDING_API_KEY | OPENAI_EMBEDDING_MODEL (text-embedding-3-small). OPENAI_EMBEDDING_BASE_URL sends embeddings to another OpenAI-compatible server. Set OPENAI_EMBEDDING_DIMENSIONS for a model agentmemory does not know |
| voyage | VOYAGE_API_KEY | |
| cohere | COHERE_API_KEY | |
| gemini | GEMINI_API_KEY | gemini-embedding-001, requested at 768 dimensions |
| openrouter | OPENROUTER_API_KEY | OPENROUTER_EMBEDDING_MODEL (default openai/text-embedding-3-small) |

The LLM provider and the embedding provider are separate choices. For example, you can use EMBEDDING_PROVIDER=local with no LLM, or an Anthropic LLM with OpenAI embeddings.

> [!WARNING]
>
> The saved vector index keeps the dimension of the provider that wrote it. If you change to a provider with a different dimension, agentmemory refuses to start and names the choices: re-embed, set AGENTMEMORY_DROP_STALE_INDEX=true to discard the saved vectors, or change back. See [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).

## Language of summaries

agentmemory has no setting for the language of summaries and compressed observations. Its prompts are written in English, and the model decides the language of its output. When the source content is not English, the compression prompt asks the model to keep at least one search concept in the original language. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md) for search in other languages.

## About OPENAI_API_KEY_FOR_LLM

agentmemory no longer reads OPENAI_API_KEY_FOR_LLM. Setting it to false, true, or any other value changes nothing. It is not an off switch.

What controls an OpenAI key:

* It is used for the LLM only when AGENTMEMORY_LLM_PROVIDER=openai.
* It is used for embeddings only when EMBEDDING_PROVIDER=openai.

To use an OpenAI key for embeddings only, set EMBEDDING_PROVIDER=openai and do not set AGENTMEMORY_LLM_PROVIDER=openai. To turn all LLM use off, remove AGENTMEMORY_LLM_PROVIDER and AGENTMEMORY_ALLOW_AGENT_SDK, then restart.

## Check the active providers

Run npx @agentmemory/agentmemory status. It shows the LLM and embedding providers in use. When a key is present without a chosen provider, it prints the line to add. At startup the worker also logs Provider: <name> (<model>) and Embedding provider: <name> (<dims> dims), or Embedding provider: none (BM25-only mode).
