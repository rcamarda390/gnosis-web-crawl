---
title: "v2.2.4"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.4.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.4."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-4-2.md
---

# v2.2.4

> Source: https://docs.getbifrost.ai/changelogs/v2.2.4.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.4.

> v2.2.4 changelog - 2026-09-29

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.2.4
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.2.4
> docker run -p 8080:8080 maximhq/bifrost:v2.2.4
> ```

Bifrost(HTTP)

2.2.4

## ✨ Features

* Anthropic Between-Tools Thinking - reasoning.type: "between_tools" on chat and Responses requests, and thinking: {"type": "between_tools"} on the Anthropic drop-in route, are forwarded to Anthropic, Bedrock and Vertex with the caller's effort passed independently. Models without it get disabled or no thinking field, so a fallback to an older model never fails. The datasheet supports_between_tools_thinking field can override this
* Tool Search for GPT-5.4 and Later - defer_loading on function and MCP tools now reaches OpenAI, Azure, Bedrock and Bedrock Mantle for gpt-5.4, gpt-5.5, gpt-5.6 and gpt-6 models, so the model can search deferred tools instead of loading every tool eagerly. Other OpenAI-compatible backends still have it stripped. The datasheet supports_tool_search field can override this
* Skipped Routing Fallbacks Are Logged - A rule fallback that names no known provider is now reported in the request's routing log with the rule name and the configured entry, instead of being skipped silently

## 🐞 Fixed

* Routing Fallbacks Dropped After Restart - Legacy provider/model fallback strings are re-parsed at route time, so a custom provider registered after routing rules were decoded at boot is no longer skipped while the API still listed the fallback. Object-form fallbacks naming an unregistered or blank provider are now rejected on create and update
* Bedrock Thinking Tokens - Requests on /bedrock/model/{id}/invoke and its streaming sibling with extended thinking on are served through InvokeModel, and usage.output_tokens_details.thinking_tokens is reported in unary responses and in the message_start and message_delta events
* Encrypted Reasoning Retry After a Provider Switch - The strip-and-retry for replayed reasoning now fires on any 400 that names a reasoning token, instead of matching each provider's wording, so a mid-conversation switch such as bedrock to bedrock\_mantle heals instead of returning the 400 to the client. Gemini and Vertex thought signatures carried inside call ids are stripped as well
* OpenRouter Error Messages - The upstream provider's own error message is lifted out of error.metadata.raw, replacing the generic "Provider returned error"
* Truncated Turns on Anthropic and Gemini - Responses turns cut off by max_output_tokens or a refusal now report status incomplete with incomplete_details, streams end with response.incomplete, and the Bedrock, Gemini and Cursor drop-in routes translate that into their own stop reason. A Gemini stream that ends without a finish reason no longer reads as a clean stop
* File Data on OpenAI-Compatible Providers - file_data sent as bare base64 with a file_type is folded into a data: URL, which OpenAI and Databricks require, instead of being rejected with "Invalid base64 data URL format"
* Gemini Histories Replayed to OpenAI - A function_call input item whose id does not start with fc no longer fails OpenAI validation natively or through a fallback. The id is dropped and call_id is kept so outputs still pair
