---
title: "v2.0.0: 🐞 Fixed (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐞 Fixed (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-8.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐞 Fixed (cont. 3).

## 🐞 Fixed (cont. 3)

* Governance Rate-Limit Reset CPU - Guards against invalid reset timeouts, parallelized resting-budget flows only when absolutely required, and fixed the calendar-based alignment qualifier
* Masked Key Persistence - Never persist masked provider key previews to config storage (thanks [@eyeveil](https://github.com/eyeveil)!)
* OpenShift Arbitrary UIDs - Build-time group-0 ownership with no runtime chown (thanks [@eyeveil](https://github.com/eyeveil)!)
* Passthrough Virtual Key Attribution - Passthrough calls via the Azure api-key header now attribute to the virtual key (thanks [@eyeveil](https://github.com/eyeveil)!)
* Rerank for Custom Providers - /v1/rerank now works with custom OpenAI-compatible providers (thanks [@eyeveil](https://github.com/eyeveil)!)
* Responses Stream Usage - Persist stream usage when providers omit or reuse sequence numbers (thanks [@eyeveil](https://github.com/eyeveil)!)
* Wildcard allowed\_models Repair - Repair bare wildcard allowed_models rows that broke admin provider updates (thanks [@eyeveil](https://github.com/eyeveil)!)
* Streaming Error Panic - Nil-safe tracing span lookup prevents panics on streaming errors (thanks [@eyeveil](https://github.com/eyeveil)!)
* Anthropic Tool ID Sanitization - Sanitize tool_use/tool_result ids to Anthropic's charset (thanks [@Shaik-Sirajuddin](https://github.com/Shaik-Sirajuddin)!)
* Realtime Transcription Sessions - Support GA transcription-type sessions in POST /v1/realtime/client_secrets (thanks [@Shaik-Sirajuddin](https://github.com/Shaik-Sirajuddin)!)
* Diarized Transcription - Support diarized_json segments and ElevenLabs speaker passthrough (thanks [@Shaik-Sirajuddin](https://github.com/Shaik-Sirajuddin)!)
* Model Discovery - Skip disabled keys when scheduling model-discovery fetches (thanks [@Shaik-Sirajuddin](https://github.com/Shaik-Sirajuddin)!)

## 🐞 Fixed (cont. 4)

* MCP Timeout Placeholder - Show the real global default in the MCP tool execution timeout placeholder (thanks [@Shaik-Sirajuddin](https://github.com/Shaik-Sirajuddin)!)
* Redacted Thinking Round-Trip - Round-trip Anthropic redacted_thinking blocks on the Responses surface (thanks [@fus3r](https://github.com/fus3r)!)
* Streaming Accumulation - Preserve citation annotations and finish_reason in the accumulated streaming response (thanks [@fus3r](https://github.com/fus3r)!)
* Gemini Grounded Streaming - Reset web-search flag when recycling pooled stream state so web_search_call items keep emitting (thanks [@fus3r](https://github.com/fus3r)!)
* Bedrock Truncation Signal - Signal max_output_tokens truncation on the Responses API (thanks [@jeremym-tanium](https://github.com/jeremym-tanium)!)
* Bedrock Reasoning Config - Preserve reasoning_config on cross-provider translation so fallbacks keep extended thinking (thanks [@Purvi09](https://github.com/Purvi09)!)
* Anthropic tool\_search - Forward and rebuild server-side tool_search on the Responses path (thanks [@ws4charlie](https://github.com/ws4charlie)!)
* OpenAI Responses Input - Strip role from non-message input items (thanks [@nettee](https://github.com/nettee)!) and serialize compaction request input correctly (thanks [@mcclurmc](https://github.com/mcclurmc)!)
* additional\_tools Support - Added additional_tools message type support, preserving nested tool types on /v1/responses
* Plugin Stream Errors - Emit structured plugin stream errors on integration routes (thanks [@jeffhos](https://github.com/jeffhos)!)
* Pooled Object Hygiene - Zero pooled ChannelMessage references on release and sweep orphaned deferred spans in trace store TTL cleanup (thanks [@citrocat](https://github.com/citrocat)!)
* Hybrid Log Token Usage - Rebuild token usage from denormalized columns in hybrid log list (thanks [@G-XD](https://github.com/G-XD)!)
* MCP Tool Ordering - Deterministic MCP tool ordering for prompt cache stability
