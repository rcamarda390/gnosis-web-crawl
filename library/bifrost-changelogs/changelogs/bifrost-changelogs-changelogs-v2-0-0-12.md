---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-11.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-13.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* [#5113](https://github.com/maximhq/bifrost/issues/5113) - Gemini/Vertex streaming stops emitting web\_search\_call items after first grounded request
* [#5432](https://github.com/maximhq/bifrost/issues/5432) - Add TTS and STT support for OpenRouter
* [#5472](https://github.com/maximhq/bifrost/issues/5472) - \[Bug]: Bedrock rejects office/PDF document uploads via OpenAI type:"file" - "The PDF specified was not valid"
* [#5871](https://github.com/maximhq/bifrost/issues/5871) - \[Bug]: AWS Bedrock Mantle streaming is broken
* [#5874](https://github.com/maximhq/bifrost/issues/5874) - \[Bug]: SSE heartbeat frame aborts streams for openai-go ssestream consumers (\< v3.43.0) with "unexpected end of JSON input"
* [#5885](https://github.com/maximhq/bifrost/issues/5885) - \[Bug]: v1.6.8 omits message\_start.message.usage on Bedrock-backed providers, breaking @ai-sdk/anthropic streaming
* [#5900](https://github.com/maximhq/bifrost/issues/5900) - \[Bug]: Streaming continuation chunks materialize omitted tool-call metadata as null
* [#5978](https://github.com/maximhq/bifrost/issues/5978) - \[Bug]: Gemini egress reports truncated responses as FinishReason OTHER, IncompleteDetails switch matches a string that never occurs
* [#6044](https://github.com/maximhq/bifrost/issues/6044) - \[Bug]: normalizeOpenAIReasoningEffort maps 'minimal' to 'low' for ALL OpenAI models, even ones that natively support 'minimal'
* [#6240](https://github.com/maximhq/bifrost/issues/6240) - \[Bug]: GenAI SSE heartbeat framing causes @google/genai to silently drop the following data event
* [#6248](https://github.com/maximhq/bifrost/issues/6248) - \[Bug]: OpenRouter embedding models missing from Semantic Cache dropdown
* [#6334](https://github.com/maximhq/bifrost/issues/6334) - \[Bug]: Gemini/Vertex provider fails on Claude Code assistant prefills and mid-conversation system turns (Gemini 3.6 Flash & 3.7 Flash HTTP 400)

## 🐙 Closed GitHub Issues (cont. 3)

* [#6342](https://github.com/maximhq/bifrost/issues/6342) - \[Bug]: Anthropic ingress with bedrock/ prefix restructures replayed thinking blocks, wedging multi-turn tool use on claude-opus-4-8
* [#6416](https://github.com/maximhq/bifrost/issues/6416) - \[Bug]: Provider key update silently clears "name" when omitted, then the unique-name index 409s subsequent updates
* [#6457](https://github.com/maximhq/bifrost/issues/6457) - \[Bug]: OpenCode chat endpoints drop max completion limit

Core

1.8.3
