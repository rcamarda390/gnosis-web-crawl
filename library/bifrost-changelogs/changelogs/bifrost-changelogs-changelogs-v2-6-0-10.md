---
title: "v2.6.0: 🐙 Closed GitHub Issues (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🐙 Closed GitHub Issues (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-9.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-11.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🐙 Closed GitHub Issues (cont. 4).

## 🐙 Closed GitHub Issues (cont. 4)

* fix: anthropic - a deferred web search is replayed without a made-up web_search_tool_result, and its late result stays in place on replay, Responses and streams
* fix: anthropic - history with MCP or server-tool blocks no longer sends a roleless message to OpenAI-compatible providers; Responses items with no chat equivalent are dropped on the Responses-to-Chat fallback (thanks [@1AbdullahButt](https://github.com/1AbdullahButt)!)
* fix: bedrock - /anthropic/v1/messages with output_config.format streams one well-formed text block, and plain-text answers are no longer lost
* fix: bedrock - honour network_config.base_url and apply the dial-time address policy to the net/http client
* fix: bedrock - a caller's anthropic_beta on Converse is merged with derived betas (thanks [@fus3r](https://github.com/fus3r)!)
* fix: bedrock - InvokeModel keeps tool_reference blocks inside a client tool_result (thanks [@kunalgoesbyken](https://github.com/kunalgoesbyken)!)
* fix: bedrock - Claude Responses requests with computer tools go through InvokeModel, and replayed tool_use blocks keep toolset_name (thanks [@davidelct](https://github.com/davidelct)!)
* fix: vertex - Anthropic betas are sent in the anthropic-beta header, including on CountTokens
* fix: bedrock mantle - unsupported effort-dependent sampling parameters are stripped for OpenAI models
* fix: logprobs survive conversion between Chat Completions and Responses
* fix: gemini - function calls without an ID get unique IDs and pair with responses in order
* fix: chat custom tools keep the name and description nested under custom
* fix: gemini - image output_format and output_compression map to Vertex image output options, and the Gemini API no longer receives options it rejects (thanks [@carlreid](https://github.com/carlreid)!)
* fix: mistral - reasoning_effort follows the model's datasheet ladder

## 🐙 Closed GitHub Issues (cont. 5)

* fix: elevenlabs - speech with_timestamps returns character times instead of null (thanks [@abmorrill4](https://github.com/abmorrill4)!)
  > [!WARNING]
  >
  > Breaking for Go SDK users: SpeechAlignment.CharStartTimesMs / CharEndTimesMs are renamed to CharacterStartTimesSeconds / CharacterEndTimesSeconds (JSON char_*_times_ms → character_*_times_seconds).
* fix: elevenlabs - non-streaming wav speech returns a real WAV file
* fix: openai - empty text, srt and vtt transcriptions are valid responses
* fix: openai - streaming speech on tts-1 and tts-1-hd returns a 400
* fix: gemini - audio fileData parts are no longer treated as transcription
* fix: vertex - model listing on us and eu keys uses the regional endpoint host, and token errors show the underlying cause
* fix: streams cancelled before the upstream's first byte run their terminal post-hooks
* chore: brotli 1.2.8 and dependency updates
* chore: upgraded Go to 1.27.4

Framework

1.13.0
