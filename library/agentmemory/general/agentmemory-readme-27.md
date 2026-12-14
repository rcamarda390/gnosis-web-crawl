---
title: "agentmemory README: Local models (Ollama / LM Studio / vLLM)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Local models (Ollama / LM Studio / vLLM)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-26.md
  - by-subject/agentmemory/general/agentmemory-readme-28.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Local models (Ollama / LM Studio / vLLM).

## Local models (Ollama / LM Studio / vLLM)

agentmemory talks to any OpenAI-API-compatible server, so anything that exposes /v1/chat/completions works without code changes. No paid keys, no cloud, no rate limits; runs entirely on your hardware.

Ollama (default port 11434):

```bash
ollama pull qwen3:8b   # or qwen3:4b, gpt-oss:20b, qwen3-coder:30b, etc.
ollama serve
```

```env
# ~/.agentmemory/.env
AGENTMEMORY_LLM_PROVIDER=openai
OPENAI_API_KEY=ollama                          # any non-empty string; Ollama ignores it
OPENAI_BASE_URL=http://localhost:11434/v1
OPENAI_MODEL=qwen3:8b
```

LM Studio (default port 1234):

Open LM Studio → Local Server tab → Start Server. Pick any chat model from the picker (Qwen 3, gpt-oss, DeepSeek R1, etc.).

```env
# ~/.agentmemory/.env
AGENTMEMORY_LLM_PROVIDER=openai
OPENAI_API_KEY=lmstudio                        # any non-empty string; LM Studio ignores it
OPENAI_BASE_URL=http://localhost:1234/v1
OPENAI_MODEL=qwen3-8b                          # match the model name from LM Studio
```

vLLM / llama.cpp / Text Generation Inference: same shape. Point OPENAI_BASE_URL at whatever URL your server exposes and set OPENAI_MODEL to a name your server will accept.

Model picks for memory work: compression and summarization are short tasks (<2K tokens in, <500 tokens out) where a 7B instruct model is plenty. Recommendations:

| Model | Size | Why |
|-------|------|-----|
| qwen3:8b | ~5.2 GB | Balanced default on a 16 GB machine; strong at extraction and tool-shaped text |
| qwen3:4b | ~2.6 GB | Smallest sane option; fine for compression, weaker for graph extraction |
| qwen3-coder:30b | ~19 GB | Best local pick for code-shaped sessions (30B MoE, 3.3B active) on 24-32 GB hardware |
| gpt-oss:20b | ~14 GB | Strong general model that fits 16 GB RAM |
| deepseek-r1:8b | ~5.2 GB | Reasoning distill; slower but cleaner extractions |

## Local models (Ollama / LM Studio / vLLM) (cont. 1)

Qwen 3 models think by default and can burn the whole token budget on reasoning before any output. Set AGENTMEMORY_LLM_NOTHINK=1 to append /no_think to graph-extraction prompts, and raise MAX_TOKENS (16384 works) if extractions come back empty.

Reasoning-class models (o1-style with <think> blocks) can return empty content with a reasoning field your local server may not surface. If extractions come back blank, switch to a non-reasoning model first. The OPENAI_REASONING_EFFORT=none env can also disable thinking on Ollama Cloud thinking models that mirror the OpenAI reasoning schema.

Local embeddings ship as an optional dependency but are not enabled by default. Set EMBEDDING_PROVIDER=local to opt into Xenova/all-MiniLM-L6-v2 (384-dim). The first embedding request downloads the model; inference is on-device afterward. Vectors stay disabled unless a local provider or a remote provider with its key is configured.

## Cost-aware model selection

Start keyless for capture and keyword recall. Enable EMBEDDING_PROVIDER=local for on-device semantic search after the initial model download. LLM-written compression requires a provider and AGENTMEMORY_AUTO_COMPRESS=true; it can make a request for each captured observation, so check your provider's current pricing before enabling it.

The viewer and agentmemory status show the active providers. Local OpenAI-compatible servers work with the same configuration shape as hosted providers.
