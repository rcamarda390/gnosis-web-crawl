---
title: "v2.3.1: 🐞 Fixed (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🐞 Fixed (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-5.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🐞 Fixed (cont. 2).

## 🐞 Fixed (cont. 2)

* Tool Search Round-Trips - Deferred tools on OpenAI gpt-5.4+ (and Azure and Bedrock gpt) get the tool_search OpenAI requires instead of a 400. OpenAI tool_search_call and tool_search_output items render for /anthropic clients. Claude's server tool search server_tool_use and tool_search_tool_result blocks replay unchanged, and tool_reference blocks in a client tool_result survive on the Anthropic and Vertex routes (thanks [@CMWR421](https://github.com/CMWR421)!)
* Client web\_search and web\_fetch Tools - On the Anthropic endpoint, a client tool_use named web_search or web_fetch stays a function call instead of becoming a server tool call, so its tool_result is no longer orphaned and Bedrock stops rejecting the replay (thanks [@17jmumford](https://github.com/17jmumford)!)
* Bedrock Prompt Caching - Anthropic automatic caching (top-level cache_control) now creates a Bedrock cache point after the last cacheable block instead of being dropped, and cache_control on a tool message emits one standalone cachePoint after the toolResult
* OpenRouter Claude Cache Markers - cache_control markers to Claude models on OpenRouter are clamped to four, so Claude no longer rejects the request
* Parallel Tool Calls on Claude - parallel_tool_calls: false and tool_choice.disable_parallel_tool_use reach Claude on every path (Anthropic Responses, Bedrock, Vertex), not only /v1/chat/completions to Anthropic direct
* Responses Instructions with System Messages - Top-level instructions are no longer dropped when the input also has a system or developer message; they lead the system prompt as OpenAI does
* Chat Tool Results on Responses Models - Tool messages with array content use Responses input block types, and an empty tool result keeps output: "", so OpenAI and Azure no longer reject the converted request
* Responses Streaming Wire Format - Lifecycle events no longer send output: null and no longer carry an invalid item object, which crashed or aborted strict clients

## 🐞 Fixed (cont. 3)

* Responses Input Items - configuration_update items reach OpenAI with their reasoning effort (and are dropped on routes that cannot accept them), and replayed assistant messages with an id keep their status
* Converted Chat Stream Identity - Chat streams served through the Responses conversion carry the upstream id, model and created on every chunk, so clients no longer see empty text
* Gemini Prompt Blocks - A prompt Gemini or Vertex refuses outright (promptFeedback.blockReason) returns an error instead of a completed response with empty output
* Reasoning Token Usage - Gemini and Vertex batch results include thinking tokens in completion_tokens and report reasoning_tokens, and SGLang's top-level usage.reasoning_tokens maps to completion_tokens_details (thanks [@Shashank2985](https://github.com/Shashank2985)!)
* Bedrock Converse Round-Trip - Converse responses keep stopReason and additionalModelResponseFields verbatim
* Prompt Cache Mode on Bedrock Converse - prompt_cache_options in additionalModelRequestFields on /bedrock Converse and ConverseStream now reaches OpenAI, Azure and Bedrock Mantle gpt-5.6 models. Send {"mode": "explicit"} with a cachePoint after the system prompt to cache only the system prompt, or without a cachePoint to turn caching off
* Azure Deployments Route - Unknown chat fields are forwarded on the /openai/deployments/... route instead of being dropped
* Decisions - Custom OpenAI-base providers are gated on /v1/decisions by their allowed requests alone, so models outside OpenAI's own list are no longer rejected with unsupported_operation, and answer objects a model JSON-encodes as strings are recovered
* Zero-Key Custom Providers in Routing - A custom provider with no keys no longer claims every model during provider inference, and no_key_supports_model no longer stops the fallback chain
