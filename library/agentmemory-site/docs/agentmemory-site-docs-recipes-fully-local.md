---
title: "Fully local"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/fully-local.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Fully local."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-fully-local-2.md
---

# Fully local

> Source: https://www.agent-memory.dev/docs/recipes/fully-local.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Fully local.

> Run AgentMemory with a local LLM from Ollama or LM Studio and on-device embeddings, so no session content goes to a cloud provider.
AgentMemory needs no model for capture, saving, and keyword recall. This recipe adds the optional model features with local software only:
\* \*\*LLM features\*\* such as summaries, consolidation, and graph extraction use an OpenAI-compatible server on your machine.
\* \*\*Semantic search\*\* uses the on-device Xenova/all-MiniLM-L6-v2 embedding model.

## 1. Start a local model server

> [tab] Ollama
>
> Ollama listens on port 11434. Pull a model and start the server:
>
> ```bash theme={"dark"}
> ollama pull qwen3:8b
> ollama serve
> ```
> [tab] LM Studio
>
> LM Studio listens on port 1234. Load a chat model and start the local server from the LM Studio app. Note the model name that LM Studio shows.

## 2. Configure AgentMemory

Add these lines to ~/.agentmemory/.env:
> [tab] Ollama
>
> ```env ~/.agentmemory/.env theme={"dark"}
> AGENTMEMORY\_LLM\_PROVIDER=openai
> OPENAI\_BASE\_URL=http://localhost:11434
> OPENAI\_API\_KEY=local
> OPENAI\_MODEL=qwen3:8b
> EMBEDDING\_PROVIDER=local
> ```
> [tab] LM Studio
>
> ```env ~/.agentmemory/.env theme={"dark"}
> AGENTMEMORY\_LLM\_PROVIDER=openai
> OPENAI\_BASE\_URL=http://localhost:1234
> OPENAI\_API\_KEY=local
> OPENAI\_MODEL=
> EMBEDDING\_PROVIDER=local
> ```
| Setting | Why |
| - | - |
| AGENTMEMORY\_LLM\_PROVIDER=openai | Selects the OpenAI-compatible provider. Without this line, LLM features stay off |
| OPENAI\_BASE\_URL | Your local server. AgentMemory adds /v1 when the URL has no path, so http://localhost:11434 and http://localhost:11434/v1 both work |
| OPENAI\_API\_KEY | Any non-empty value. The provider requires a key, and local servers ignore it |
| OPENAI\_MODEL | A model name that your local server accepts |
| EMBEDDING\_PROVIDER=local | On-device embeddings for semantic search. No API key |

## 3. Restart and check

```bash theme={"dark"}
npx -y @agentmemory/agentmemory stop
npx -y @agentmemory/agentmemory
```
In another terminal:
```bash theme={"dark"}
npx -y @agentmemory/agentmemory status
```
\*\*Expect:\*\* Provider: ✓ llm instead of ✗ noop (LLM features off), and Embeddings: ✓ local (384 dims) instead of bm25-only. The status shows your configuration. The Health tab in the viewer at http://localhost:3113 shows provider errors if the model server is not reachable. The first embedding request downloads the embedding model, so it needs network access one time. After that, inference runs on your machine.
