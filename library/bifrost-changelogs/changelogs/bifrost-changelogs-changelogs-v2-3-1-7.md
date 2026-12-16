---
title: "v2.3.1: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-8.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* feat: openapi MCP connection type, backed by an in-process server built through the new MCPConfig.InProcessServerFactory hook
* feat: cache\_control on chat assistant tool\_calls reaches the Anthropic and Bedrock tool\_use block
* feat: native decisions on Azure (Microsoft-Decision-1) and Databricks (ai\_decide), and Typesafe image assets by reference plus box questions
* feat: Vertex keys accept use\_session\_routing to send the prompt cache key as sessionId
* feat: NetworkConfig.ExtraHeaders values accept env. and vault. references and are fully redacted in API responses
* feat: Mistral streamed thinking blocks map to reasoning, and assistant reasoning is dropped before sending to avoid 422 extra\_forbidden
* feat: code mode adds the json and math Starlark modules, returns failed tool calls as error values, trims replies to what the script prints and returns, and adds tracebacks and accurate error hints
* feat: spans carry the stored prompt (bifrost.prompt.id/name/version), MCP client name and bifrost.mcp.tool.is\_error, and the inbound W3C tracestate; A2A operations export complete observability data
* feat: Antigravity CLI and Antigravity Desktop user agent detection
* fix: Anthropic tool\_reference blocks in a client tool\_result survive for custom tool search (thanks [@CMWR421](https://github.com/CMWR421)!)
* fix: Claude server tool search blocks replay unchanged
* fix: Bedrock creates a cache point for Anthropic automatic caching and emits a standalone cachePoint after toolResult
* fix: Bedrock Converse prompt\_cache\_options in additionalModelRequestFields reaches Params.PromptCacheOptions, so gpt-5.6 targets run in the caller's cache mode
* fix: OpenRouter clamps cache\_control markers to four for Claude models
* fix: parallel\_tool\_calls false reaches Claude on every path
* fix: Responses instructions are merged ahead of system and developer messages instead of dropped

## 🐙 Closed GitHub Issues (cont. 3)

* fix: chat tool results convert to Responses input block types and keep an empty output
* fix: Responses lifecycle events no longer send output null or an invalid item object
* fix: configuration\_update items are forwarded with their reasoning effort, and assistant messages with an id keep their status
* fix: converted chat streams keep id, model and created on every chunk
* fix: Gemini promptFeedback.blockReason returns an error instead of an empty completed response
* fix: SGLang top-level usage.reasoning\_tokens maps to completion\_tokens\_details
* fix: Bedrock Converse responses keep stopReason and additionalModelResponseFields verbatim
* fix: Azure deployments route forwards unknown chat fields
* fix: custom OpenAI-base providers are gated on decisions by allowed requests alone, and stringified decision answer objects are recovered
* fix: no\_key\_supports\_model no longer stops the inferred fallback chain
* fix: Agent Gateway OAuth caches bounded at 5,000 entries, A2A relay goroutine leak, destination permissions and credential boundaries
* fix: code mode stubs render restored tool schemas, and nested tool results arrive as structured values
* chore: Go 1.27.2
* \[fix]: Gemini and Vertex batch results include thinking tokens (thoughtsTokenCount) in completion\_tokens and report reasoning\_tokens [@Shashank2985](https://github.com/Shashank2985)
* \[fix]: Anthropic-compatible requests keep a client tool\_use named web\_search or web\_fetch as a function call. Only server\_tool\_use blocks become web\_search\_call / web\_fetch\_call, so the tool\_result is no longer orphaned and Bedrock stops rejecting the replay with "toolResult blocks ... exceeds the number of toolUse blocks" [@jacob-pattern](https://github.com/jacob-pattern)
