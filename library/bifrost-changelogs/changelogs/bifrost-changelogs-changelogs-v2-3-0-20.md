---
title: "v2.3.0: 🐞 Fixed (cont. 9)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 9)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-19.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-21.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 9).

## 🐞 Fixed (cont. 9)

* Anthropic Error and Stop Fidelity - error.type in Anthropic error envelopes now matches the HTTP status or a documented Anthropic type instead of defaulting to api_error or leaking gRPC names such as INVALID_ARGUMENT, and stop_reason: "stop_sequence" with the matched stop_sequence is preserved, including Claude on Vertex (thanks [@jimseiwert](https://github.com/jimseiwert)!)
* Anthropic Extra Params Through Bedrock - Opted-in extra params on Anthropic and PydanticAI requests now reach Bedrock (thanks [@wangrat](https://github.com/wangrat)!)
* Responses Conversion Fixes - A failed tool result's status: "incomplete" is kept on OpenAI Responses, multi-part assistant output_text maps to text on chat completions instead of 422, cache_control, citations, prompt_cache_breakpoint and cachePoint survive content block copies, history output_text without logprobs is no longer sent as "logprobs": null, and streamed Responses events keep extra_fields on the /openai/v1/responses drop-in (thanks [@shreyanshj10](https://github.com/shreyanshj10), [@Shashank2985](https://github.com/Shashank2985)!)
* Assistant Role on Converted Streams - Chat streams served from a Responses upstream now send delta.role: "assistant" exactly once, so clients such as LangChain.js no longer drop tool calls from turns with only reasoning and function calls (thanks [@hmdsefi](https://github.com/hmdsefi)!)
* Request Fidelity Fixes - Cohere replays put thinking before text; /v1/decisions emulation no longer forces tool_choice: required on models that reject it; service_tier, speed and inference_geo survive the chat-to-Responses bridge in both directions and on streams; bare Perplexity sonar is no longer sent to /v1/responses; MCP server_label round-trips on mcp_list_tools and mcp_call items; legacy /v1/complete prompts already framed as Human:/Assistant: are not wrapped again (also on Bedrock)

## 🐞 Fixed (cont. 10)

* Gemini Responses Path Parity - On /v1/responses, the Go SDK, Vertex and bare-model /genai, JSON mode is no longer sent with function tools to pre-Gemini-3 models, Gemini-native tools without a Responses form (retrieval, googleSearchRetrieval, enterpriseWebSearch, googleMaps, urlContext, computerUse) are forwarded byte for byte, candidateCount, logprobs, responseLogprobs and seed are kept, multiple candidates are no longer flattened, and urlContextMetadata is carried back
* Gemini Provider Fixes - Function tools without input_schema are declared instead of dropped and parallel tool results are reordered to call order for Vertex, tool output with a $ref key is sent as a string instead of failing with 400, n maps to candidateCount on Gemini and Vertex chat, streaming Responses keeps output items when parts and finishReason share a frame, the Authorization header is dropped when x-goog-api-key is set for Vertex Express, and image, Imagen and transcription extra params survive retries and fallbacks (thanks [@jimseiwert](https://github.com/jimseiwert), [@axelray-dev](https://github.com/axelray-dev), [@wofiporia](https://github.com/wofiporia), [@SandyDRawat](https://github.com/SandyDRawat)!)
* Gemini Embedding Params and Transcription Cost - A request-level taskType or title now reaches every entry of a Gemini :batchEmbedContents request instead of leaking to the top level, and transcription pricing uses the provider-reported usage.cost (for example OpenRouter voxtral) instead of the datasheet (thanks [@hmdsefi](https://github.com/hmdsefi)!)
* GenAI Raw Body on Non-Google Targets - GenAI requests that fall back to a non-Google provider, or target Claude, Mistral, Llama or other Model Garden models on Vertex, are now converted instead of receiving the raw Gemini body (which failed with Missing required parameter: 'model')
