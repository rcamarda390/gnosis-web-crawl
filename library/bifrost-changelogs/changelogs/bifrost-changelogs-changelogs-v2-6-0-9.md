---
title: "v2.6.0: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-8.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-10.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* feat: baseten - new provider for Model APIs and dedicated deployments: chat, Responses, embeddings, transcription, decisions through System One, image generation on dedicated deployments (including /predict URLs) and rerank on BEI deployments
* feat: kimchi - new provider for chat, Responses, embeddings and list models (thanks [@arnasnn](https://github.com/arnasnn)!)
* feat: machgen - new provider for image generation, image edit and async video generation (submit, retrieve, download), with model listing (thanks [@nishkarsh-machgen](https://github.com/nishkarsh-machgen)!)
* feat: soniox - new provider for async speech-to-text, text-to-speech with streaming, speech sessions and real-time transcription
* feat: sarvam - chat and model listing move to Token Factory v2, and Sarvam Prism serves decisions (thanks [@vikashmaddi-sarvam](https://github.com/vikashmaddi-sarvam)!)
  > [!WARNING]
  >
  > sarvam-30b is no longer served. Use sarvam-105b.
* feat: gemini - native decisions for gemini-decision-* models and an input_file part for PDFs, audio and video; empty or mistyped input is rejected before the call (thanks [@Xytronix](https://github.com/Xytronix)!)
* feat: realtime - Gemini Live on the Gemini API and Vertex, Vertex Live through the GenAI native protocol, ElevenLabs Scribe and Soniox real-time transcription
* feat: speech sessions - SpeechSessionProvider interface for incremental text-to-speech over a WebSocket, implemented by ElevenLabs and Soniox
* feat: elevenlabs - passthrough and native WebSocket dialing for Scribe and text-to-dialogue, raw response kept for with-timestamps
* feat: vertex - text-to-speech through Cloud Text-to-Speech (Chirp) and Gemini TTS models
* feat: regex key aliases - regex: alias names over the requested model with model_id templates that reuse capture groups
* feat: usage estimation - cancelled or timed-out chat, text and Responses streams get missing usage estimated with a tokenizer, marked in usage.estimation

## 🐙 Closed GitHub Issues (cont. 3)

* feat: bedrock - native outputConfig structured output for supported models, with a one-time retry on the synthetic tool when Bedrock rejects the schema; supports_native_structured_output datasheet field
* feat: custom tools - custom (freeform) tools are rewritten as function tools for every model without native support and restored as custom calls on chat and Responses, streaming included
* feat: anthropic - forward thinking.block_binding with its beta header on the Claude API
* feat: anthropic - fast mode for claude-fable-5-2 on Vertex
* feat: databricks - OAuth M2M secrets limited to specific scopes work through a scope fallback, and scope errors show the provider's message
* feat: opencode - stable x-opencode-session header per virtual key, resolved from client headers (thanks [@sstreichan](https://github.com/sstreichan)!)
* feat: files - Files API uploads stream from a FileSource instead of a byte slice on OpenAI and Azure
* feat: websocket stream hooks return the pre-hook request, so raw relays can forward plugin edits
* feat: bifrost_provider_queue_wait_seconds timing on the attempt window
* fix: anthropic - mid-conversation system reminders keep one form across turns, decided from the emitted messages, with placement controlled by the supports_native_mid_conversation_system datasheet field; the <system-reminder> envelope drops its trailing newline and the cache breakpoint stays on the marked block
* fix: vertex - Claude request bodies always end with tools, system, messages so prompt cache reads hit
* fix: anthropic - streamed usage counts each cached prompt token once on chat, Responses and passthrough streams (thanks [@is911](https://github.com/is911) and [@wangkanai](https://github.com/wangkanai)!)
* fix: prompt cache auto-injection checks an alias's canonical model (thanks [@bardrop](https://github.com/bardrop)!)
* fix: prompt_cache_options reaches only models that accept it
