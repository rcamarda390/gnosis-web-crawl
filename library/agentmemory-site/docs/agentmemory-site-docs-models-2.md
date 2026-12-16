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
AGENTMEMORY\_LLM\_PROVIDER=openai
OPENAI\_BASE\_URL=http://localhost:11434/v1
OPENAI\_API\_KEY=local
OPENAI\_MODEL=qwen3:8b
```
For an http:// base URL, any non-empty OPENAI\_API\_KEY counts as a key. Local servers ignore it. The [Fully local recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-fully-local.md) has the full setup for Ollama and LM Studio.

## Embedding providers

Set EMBEDDING\_PROVIDER. Without it, search uses BM25 and can also use a ready graph index.
| EMBEDDING\_PROVIDER | Key | Notes |
| - | - | - |
| local | None | Xenova/all-MiniLM-L6-v2, 384 dimensions, on your machine. The first request downloads the model |
| openai | OPENAI\_API\_KEY, or OPENAI\_EMBEDDING\_API\_KEY | OPENAI\_EMBEDDING\_MODEL (text-embedding-3-small). OPENAI\_EMBEDDING\_BASE\_URL sends embeddings to another OpenAI-compatible server. Set OPENAI\_EMBEDDING\_DIMENSIONS for a model agentmemory does not know |
| voyage | VOYAGE\_API\_KEY | |
| cohere | COHERE\_API\_KEY | |
| gemini | GEMINI\_API\_KEY | gemini-embedding-001, requested at 768 dimensions |
| openrouter | OPENROUTER\_API\_KEY | OPENROUTER\_EMBEDDING\_MODEL (default openai/text-embedding-3-small) |
The LLM provider and the embedding provider are separate choices. For example, you can use EMBEDDING\_PROVIDER=local with no LLM, or an Anthropic LLM with OpenAI embeddings.
> [!WARNING]
>
> The saved vector index keeps the dimension of the provider that wrote it. If you change to a provider with a different dimension, agentmemory refuses to start and names the choices: re-embed, set AGENTMEMORY\_DROP\_STALE\_INDEX=true to discard the saved vectors, or change back. See [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).

## Language of summaries

agentmemory has no setting for the language of summaries and compressed observations. Its prompts are written in English, and the model decides the language of its output. When the source content is not English, the compression prompt asks the model to keep at least one search concept in the original language. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md) for search in other languages.

## About OPENAI\_API\_KEY\_FOR\_LLM

agentmemory no longer reads OPENAI\_API\_KEY\_FOR\_LLM. Setting it to false, true, or any other value changes nothing. It is not an off switch.
What controls an OpenAI key:
\* It is used for the LLM only when AGENTMEMORY\_LLM\_PROVIDER=openai.
\* It is used for embeddings only when EMBEDDING\_PROVIDER=openai.
To use an OpenAI key for embeddings only, set EMBEDDING\_PROVIDER=openai and do not set AGENTMEMORY\_LLM\_PROVIDER=openai. To turn all LLM use off, remove AGENTMEMORY\_LLM\_PROVIDER and AGENTMEMORY\_ALLOW\_AGENT\_SDK, then restart.

## Check the active providers

Run npx @agentmemory/agentmemory status. It shows the LLM and embedding providers in use. When a key is present without a chosen provider, it prints the line to add. At startup the worker also logs Provider:  () and Embedding provider:  ( dims), or Embedding provider: none (BM25-only mode).
