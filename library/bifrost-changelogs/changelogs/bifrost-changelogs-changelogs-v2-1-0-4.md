---
title: "v2.1.0: 🐞 Fixed"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🐞 Fixed."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-5.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🐞 Fixed.

## 🐞 Fixed

* Streaming Hangs and Connection Leaks - A patched fasthttp fixes a race when closing streams, abandoned streams are drained in the background so the upstream connection returns to the pool, streams that send only heartbeats after finish_reason now terminate, and a does_not_send_done_marker toggle on custom providers ends the stream at finish_reason for upstreams that never send [DONE]
* DeepSeek Reasoning Lost on Multi-Turn - Assistant reasoning_content is aliased instead of stripped for Groq and Cerebras, so thinking survives multi-turn requests on the OpenAI-compatible inbound
* Reasoning Summary Stream Events - summary_index, summary text and signatures are populated on reasoning_summary_* events for Anthropic, Bedrock and Gemini
* Responses-to-Chat finish\_reason - Chat finish_reason is derived from the Responses terminal state and incomplete details instead of being dropped
* Anthropic Stream Truncation - response.incomplete and response.failed emit proper message_delta, message_stop and error events instead of truncating the stream, and a missing terminal text suffix is synthesized from output_text.done
* Anthropic-on-Vertex Passthrough - Usage and stream terminal detection for Anthropic models in Vertex GenAI passthrough mode go through the Anthropic parsers
* Anthropic Passthrough for Non-Claude Models - Raw-body passthrough is cleared based on the resolved provider and model pair, so non-Claude models on Vertex, Azure and Bedrock Mantle are converted instead of forwarded as Anthropic payloads, and it is also cleared when the provider does not support the output config format
* Unsupported Reasoning Signature - The encrypted reasoning signature is stripped when the upstream reports the field as unsupported, such as Bedrock Converse replaying a Claude signature onto a non-Anthropic model

## 🐞 Fixed (cont. 1)

* Bedrock Reasoning Blocks - Unsigned reasoning blocks are dropped from Converse replays to Claude, which rejects them, while Nova and MiniMax keep receiving them, and native Grok or OpenAI reasoning summaries on Converse responses are rendered instead of dropped
* Bedrock Null Content on Empty Assistant Messages - An assistant message with no text and no tool calls no longer serializes as content:null, which Converse rejected outright (thanks [@Jesse-Schultz-Relativity](https://github.com/Jesse-Schultz-Relativity)!)
* Bedrock Model Routing to Converse - Bedrock models route to the Converse API as intended
* GenAI Signature Drop - Standalone thoughtSignature parts with empty text are no longer dropped on native GenAI
* Ollama max\_tokens - Ollama receives max_tokens instead of the unsupported max_completion_tokens
* Cohere Rerank Documents - Rerank documents are sent as Cohere v2 strings rather than objects (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* Nullable Response Fields - Spec-required nullable response fields are marshalled as null instead of omitted (thanks [@PSR94](https://github.com/PSR94)!)
* Model Arrays from OpenAI-Compatible APIs - Top-level arrays returned by OpenAI-compatible model listings are accepted (thanks [@dani29](https://github.com/dani29)!)
* GPT-6 Astra Reasoning Effort - Max reasoning effort is preserved instead of being downgraded to high (thanks [@nettee](https://github.com/nettee)!)
* Forced Tool Choice - Anthropic tool_choice: any maps to required on OpenAI egress, gated on the provider capability flag (thanks [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)!)
* Azure Reasoning Efforts - Reasoning effort handling for Azure-hosted models
* Thinking Block Modification Error - Replayed thinking blocks no longer trigger a modification error
* Custom Provider in List Models - Custom providers are skipped in list models when the request is not allowed to use them
