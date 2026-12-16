---
title: "v2.4.0: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-9.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* feat: relays to non-LLM APIs with a single credential, per-route pricing and usage mapping, streaming, header matchers on any header name, and relay plugin hooks for access, budgets and logging
* feat: AWS SageMaker provider for real-time endpoints (OpenAI-compatible chat) plus InvokeEndpoint and InvokeEndpointWithResponseStream passthrough
* feat: MiniMax provider for chat, Responses, image generation, video generation, speech and transcription
* feat: BytePlus ModelArk provider for Seed chat, native Responses, multimodal embeddings, Seedream image generation, editing and streaming, and Seedance video generation with task options
* feat: Azure AI Speech text-to-speech and transcription (use\_speech\_endpoints), Voice Live realtime sessions (use\_voice\_live\_endpoints) and GPT Live, with voices in list models, Ocp-Apim-Subscription-Key support, the served model and billing header, and Whisper usage derived from audio duration
* feat: Bedrock Nova Sonic realtime through the OpenAI Realtime translator and a RealtimeConnector for providers that do not speak WebSocket
* feat: mcp-go v1.3.0 with a global and per-server max protocol version, upstream prompts, resources and resource templates, tool output schemas, titles, icons and multimodal results, tools/list\_changed notifications, CIMD client registration, and HTTP connection reuse for per-call clients
* feat: GitHub Copilot keys take a PAT or OAuth token, Claude models route to /v1/messages, and OpenAI models get native Responses and embeddings
  > [!WARNING]
  >
  > The GitHub App installation mode and GithubCopilotKeyConfig are removed. A GitHub Copilot key needs a token in value.
* feat: native decisions on vLLM, SGLang, Databricks System One and Azure gpt-6-luna; OpenAI decisions accept conversation items, JSON parts and prompt caching
* feat: per-provider passthrough route allowlist, reachable for custom providers through x-model-provider

## 🐙 Closed GitHub Issues (cont. 3)

* feat: Vertex aliases route to custom OpenAI-format Vertex endpoints through vertex\_endpoint
* feat: Gemini 4 receives a thinking budget as thinkingLevel (up to 1024 low, up to 8192 medium, higher high)
* feat: Gemini long-decode continuation tokens are passed through
* feat: Fireworks Responses requests honour disable\_store
* feat: Databricks lists the key's models and aliases in /v1/models
* feat: developer messages are sent as system to models whose datasheet row sets supports\_developer\_role to false, and mid-conversation system messages are folded for models that reject them (thanks [@salarali](https://github.com/salarali)!)
* feat: opted-in metadata propagates to realtime and Live units
* feat: Tracer.HoldTraceFlush and Span.SetStartTime
* fix: anthropic - native Sonnet 5.5 requests forward the caller's reasoning and sampling settings on both the typed and raw paths (thanks [@valentinyanakiev](https://github.com/valentinyanakiev)!)
* fix: anthropic - streaming message\_delta keeps its required delta object and reports only the usage the upstream sent (thanks [@valentinyanakiev](https://github.com/valentinyanakiev)!)
* fix: deepseek - document content is rejected before egress on the Anthropic endpoint (thanks [@valentinyanakiev](https://github.com/valentinyanakiev)!)
* fix: omit synthetic reasoning signature on bridged Chat Completions thinking blocks (thanks [@rxchitrx](https://github.com/rxchitrx)!)
* fix: Gemini/Vertex tool-call ids reach the provider without the embedded thought signature - functionCall.id and functionResponse.id are sent as the base id Gemini issued, so the model no longer sees (and copies) a \~500-char id carrying the base64 signature as text; the signature still travels in thoughtSignature (thanks [@Vivek1898](https://github.com/Vivek1898)!)
