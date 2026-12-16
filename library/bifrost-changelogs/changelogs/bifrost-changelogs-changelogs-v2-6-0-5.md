---
title: "v2.6.0: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-6.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Bedrock Structured Output Streams - /anthropic/v1/messages with output_config.format on Bedrock Claude streams one well-formed text block, and a plain-text answer from a model that skips the synthetic tool is no longer lost
* Bedrock base\_url - Bedrock honours network_config.base_url for Converse, InvokeModel, the OpenAI-compatible runtime, Nova Sonic realtime and ApplyGuardrail, and its HTTP client applies the same dial-time address policy as other providers
* Bedrock Beta Headers - A caller's anthropic_beta on Bedrock Converse is merged with the betas Bifrost derives instead of replacing them, so fine-grained tool streaming and server-tool betas keep working (thanks [@fus3r](https://github.com/fus3r)!)
* Bedrock tool\_reference Blocks - Bedrock InvokeModel keeps tool_reference blocks inside a client tool_result, so deferred tools are expanded (thanks [@kunalgoesbyken](https://github.com/kunalgoesbyken)!)
* Bedrock Computer Tools - Claude Responses requests with a computer or computer_use_preview tool are served through InvokeModel instead of losing the tool, and replayed tool_use blocks keep toolset_name (thanks [@davidelct](https://github.com/davidelct)!)
* Vertex Anthropic Betas - Vertex receives Anthropic betas in the anthropic-beta header, including on CountTokens, instead of a body field it rejects
* Bedrock Mantle OpenAI Models - Unsupported effort-dependent sampling parameters are stripped for OpenAI models on Bedrock Mantle, as they are on OpenAI
* Logprobs Across Formats - Logprobs survive conversion between Chat Completions and Responses, streaming and non-streaming
* Gemini Function Call IDs - Gemini function calls without an ID get unique IDs, so parallel calls to the same tool pair with the right responses
* Nested Custom Tool Names - Chat custom tools keep the name and description nested under custom

## 🐞 Fixed (cont. 2)

* Gemini Image Output Format - output_format and output_compression map to Gemini image output options on Vertex, and the Gemini API no longer receives options it rejects (thanks [@carlreid](https://github.com/carlreid)!)
* Mistral Reasoning Effort - reasoning_effort follows each Mistral model's ladder instead of being rewritten to high
* ElevenLabs Timestamps - Speech with_timestamps returns character times instead of null (thanks [@abmorrill4](https://github.com/abmorrill4)!)
  > [!WARNING]
  >
  > Breaking for Go SDK users: SpeechAlignment.CharStartTimesMs / CharEndTimesMs are renamed to CharacterStartTimesSeconds / CharacterEndTimesSeconds, and the JSON fields char_*_times_ms become character_*_times_seconds, in seconds.
* ElevenLabs WAV and Scribe Access - Non-streaming wav speech returns a real WAV file, and Scribe transcription works with wildcard virtual keys
* Empty Transcriptions - Transcribing silence with text, srt or vtt output returns empty text instead of a 500
* Unsupported Streaming Speech Models - Streaming speech on OpenAI tts-1 and tts-1-hd returns a 400 instead of a 500
* GenAI Audio by URL - A /genai request with an audio fileData URL is answered as a multimodal prompt instead of being rejected as a transcription
* Vertex Model Listing - Model listing on us and eu keys uses the same regional endpoint host as inference, and token errors show the underlying cause
* allowed\_models and Key Aliases - A virtual key that allows a model also allows a key alias that resolves to it (thanks [@aharshit123456](https://github.com/aharshit123456)!)
* Unprefixed Models on Keyless Providers - Catalog-based provider resolution honours SkipKeySelection, so bare Claude Code model names work on the Anthropic passthrough (thanks [@cgtarmenta](https://github.com/cgtarmenta)!)
* Model Parameters After URL Sync - Stored model parameters stay in effect after the background model-parameters URL sync (thanks [@Constantine3](https://github.com/Constantine3)!)
