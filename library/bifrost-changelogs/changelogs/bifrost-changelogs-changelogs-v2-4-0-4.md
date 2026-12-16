---
title: "v2.4.0: 🐞 Fixed"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐞 Fixed."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-5.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐞 Fixed.

## 🐞 Fixed

* Startup No Longer Fails on a New Key's Unknown Grant - A virtual key added in config.json whose agent_grants (or relay_grants) named an agent or relay that is not stored failed the whole governance sync, and Bifrost exited at startup. That grant is now skipped with a warning and the key is created, as an existing key's update already did. Agent grants in config.json belong on the agent (agents[].virtual_key_ids): agents load after virtual keys, so a key cannot grant an agent declared in the same file on its first start
* Anthropic Sonnet 5.5 Passthrough - Native Sonnet 5.5 requests forward the caller's reasoning and sampling settings on both the typed and raw paths (thanks [@valentinyanakiev](https://github.com/valentinyanakiev)!)
* Anthropic message\_delta - Streaming message_delta frames keep their required delta object and report only the usage the upstream sent (thanks [@valentinyanakiev](https://github.com/valentinyanakiev)!)
* DeepSeek Document Blocks - Document content blocks are rejected before egress on DeepSeek's Anthropic endpoint, which documents them as unsupported but silently ignores them (thanks [@valentinyanakiev](https://github.com/valentinyanakiev)!)
* Bridged Thinking Signatures - Thinking blocks bridged from Chat Completions reasoning_content no longer get a synthetic signature (thanks [@rxchitrx](https://github.com/rxchitrx)!)
* Anthropic Web Search on Chat Completions - The streamed web search query stays server-side instead of leaking as an orphan tool_calls delta, and text-block citations map to annotations[].url_citation (thanks [@brianhadley2026](https://github.com/brianhadley2026)!)
* Gemini Tool-Call IDs - Gemini and Vertex receive the tool-call id they issued instead of a \~500-character id carrying the embedded thought signature, which the model copied as text (thanks [@Vivek1898](https://github.com/Vivek1898)!)

## 🐞 Fixed (cont. 1)

* Bedrock Connection Errors - A failed connection and a stream dropped after the 200 report a 502 from upstream instead of a 400, so Anthropic clients such as Claude Code get a retryable api_error (thanks [@dinhxuanvu](https://github.com/dinhxuanvu)!)
* Bedrock Streaming stop\_reason - invoke-with-response-stream ends a tool-call turn with stop_reason: tool_use instead of end_turn (thanks [@pcbeingused333](https://github.com/pcbeingused333)!)
* Native web\_search\_call Replay - OpenAI Responses requests keep the id and status of a native web_search_call, which OpenAI and Codex require on replay (thanks [@pcbeingused333](https://github.com/pcbeingused333)!)
* extra\_content-Only Stream Chunks - OpenAI-compatible chat streams forward chunks whose delta carries only extra_content (thanks [@Javtor](https://github.com/Javtor)!)
* Deterministic Datasheet Prices - Datasheet sync stores one deterministic price when bedrock and bedrock_mantle rows share a model name (thanks [@aharshit123456](https://github.com/aharshit123456)!)
* Sampling Params on Rows Without model\_parameters - Compat no longer strips every sampling param and substitutes the default max_tokens on datasheet rows without model_parameters (thanks [@ege-arhan](https://github.com/ege-arhan)!)
* Logstore Without cgo - framework/logstore builds with CGO_ENABLED=0 again (thanks [@jeremym-tanium](https://github.com/jeremym-tanium)!)
* Providers Page Load Error - The providers page shows a load error instead of the "no providers configured" onboarding screen when the providers request fails (thanks [@hmdsefi](https://github.com/hmdsefi)!)
* Anthropic Advisor Tool - Advisor passes (advisor_20260301) are billed at the advisor model's rate instead of going unbilled, and governance checks the model a server tool names against the virtual key's model restrictions
