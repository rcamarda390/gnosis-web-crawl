---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-29.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-31.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 5).

## 🐙 Closed GitHub Issues (cont. 5)

* [#8246](https://github.com/maximhq/bifrost/issues/8246) - skills\_registry: config-driven skill updates always fail - populateSkillFiles resolves the serving version via skill.LatestVersion, which configEntryToTableSkill never sets
* [#8266](https://github.com/maximhq/bifrost/issues/8266) - \[Bug]: calendar-aligned virtual key budgets reset on a rolling window after a restart
* [#8286](https://github.com/maximhq/bifrost/issues/8286) - \[Bug]: Fixed-length streamed responses silently accept premature EOF

Core

1.12.0

## 🐙 Closed GitHub Issues (cont. 6)

* feat: agent gateway runtime with A2A request, event and trace contracts, card discovery, A2A plugin pipeline, streaming, durable push delivery and opt-in private push callbacks; schemas.Tracer gains ReleaseTrace
* feat: gpt live session schemas, live provider interface and openai implementation, with sideband attach routes, the live_sideband request type and delegation error recording
* feat: add cloudflare workers ai provider with chat, responses, embeddings, model listing and native clef decisions
* feat: inject any number of named provider-configured mcp tools into chat and responses requests, past tool filters, and execute them server side including streaming
* feat: oauth\_key\_config mints bearer tokens for openai-compatible providers through a shared token cache, also used by databricks and github copilot
* feat: normalise decision requests and answers to an openai-style list shape (map form deprecated) and add openai decision converters for the openai-format route
* feat: native decision support for openai, perplexity, ollama and openrouter
* feat: emulate decisions through responses only when the request is marked by convert\_decision\_to\_responses
* feat: Typesafe can back a custom provider (base\_provider\_type "typesafe") with its own name, keys, allowed\_requests, request\_path\_overrides and keyless listing [@akshaydeo](https://github.com/akshaydeo)
* feat: complexity router decision classifier support: RequestType on routing calls and decision cost tracking
* feat: multimodal embedding input with per-item params for cohere, gemini, vertex, bedrock nova/titan and parasail
* feat: shell and apply\_patch tools, allowed\_callers translation and gemini code execution on the responses api
* feat: add ModelRetrieve operation for openai, anthropic, cohere, gemini, mistral and ollama
* feat: xai realtime provider with client-secret minting; realtime events keep their own copy of raw bytes
