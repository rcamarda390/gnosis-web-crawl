---
title: "agentmemory README: LLM Providers"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: LLM Providers."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-20.md
  - by-subject/agentmemory/general/agentmemory-readme-22.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: LLM Providers.

## LLM Providers

agentmemory sends session content to an LLM only after you select a provider with AGENTMEMORY_LLM_PROVIDER, or turn on the Claude Agent SDK fallback with AGENTMEMORY_ALLOW_AGENT_SDK=true. A key that exists in your environment for another tool is never enough. A selected provider makes LLM-backed operations available (session summaries, consolidation, reflection), but it does not enable LLM-written observation compression on its own. That path also requires AGENTMEMORY_AUTO_COMPRESS=true.

| Provider | Config | Notes |
|----------|--------|-------|
| No-op (default) | No config needed | LLM-backed compress/summarize is disabled. Synthetic compression and BM25 recall still work. See AGENTMEMORY_ALLOW_AGENT_SDK below if you used to rely on the Claude-subscription fallback. |
| Anthropic API | AGENTMEMORY_LLM_PROVIDER=anthropic + ANTHROPIC_API_KEY | Per-token billing |
| MiniMax | AGENTMEMORY_LLM_PROVIDER=minimax + MINIMAX_API_KEY | Anthropic-compatible |
| Gemini | AGENTMEMORY_LLM_PROVIDER=gemini + GEMINI_API_KEY | Gemini embeddings need EMBEDDING_PROVIDER=gemini as well |
| OpenRouter | AGENTMEMORY_LLM_PROVIDER=openrouter + OPENROUTER_API_KEY | Any model |
| OpenAI API | AGENTMEMORY_LLM_PROVIDER=openai + OPENAI_API_KEY | Default gpt-5.6-luna, override with OPENAI_MODEL |
| Local (Ollama / LM Studio / vLLM / llama.cpp) | AGENTMEMORY_LLM_PROVIDER=openai + OPENAI_API_KEY=local + OPENAI_BASE_URL=http://localhost:11434/v1 (Ollama) or http://localhost:1234/v1 (LM Studio) + OPENAI_MODEL=<your model> | Anything OpenAI-API-compatible. Zero cost, runs on your hardware. See Local models below. |
| Claude subscription fallback | AGENTMEMORY_ALLOW_AGENT_SDK=true | Opt-in only. Spawns @anthropic-ai/claude-agent-sdk sessions; it used to cause unbounded Stop-hook recursion, so it is no longer the default. |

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
