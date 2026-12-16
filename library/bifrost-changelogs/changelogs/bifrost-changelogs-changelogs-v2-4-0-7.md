---
title: "v2.4.0: 🐙 Closed GitHub Issues"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐙 Closed GitHub Issues."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-8.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐙 Closed GitHub Issues.

## 🐙 Closed GitHub Issues

* [#5649](https://github.com/maximhq/bifrost/issues/5649) - \[Bug]: defaultImageDetail fix (#5352) doesn't cover images inside function\_call\_output (tool results), Responses API to self-host vLLM still fails
* [#7189](https://github.com/maximhq/bifrost/issues/7189) - \[Bug]: Realtime audio commit blocks subsequent response.create with active-response error
* [#7319](https://github.com/maximhq/bifrost/issues/7319) - \[Bug]: /anthropic/v1/models omits max\_input\_tokens - integration list-models route never enriches from the model catalog
* [#7655](https://github.com/maximhq/bifrost/issues/7655) - \[Bug]: Anthropic web search on /v1/chat/completions leaks the search query as an orphan tool\_calls delta and drops citations
* [#8152](https://github.com/maximhq/bifrost/issues/8152) - \[Feature]: Allow setup checklist to be dismissed persistently on stateless / provider-less deployments
* [#8268](https://github.com/maximhq/bifrost/issues/8268) - \[Bug]: Providers page shows the "no providers configured" onboarding screen when the providers request fails
* [#8382](https://github.com/maximhq/bifrost/issues/8382) - \[Bug]: Bifrost 2.2.6 strips web\_search\_call.status from Responses history, breaking Codex replay
* [#8489](https://github.com/maximhq/bifrost/issues/8489) - \[Bug]: Datasheet sync stores a random price when bedrock and bedrock\_mantle rows share a model name
* [#8546](https://github.com/maximhq/bifrost/issues/8546) - \[Bug]: Gemini/Vertex receives the full _ts_-embedded call id as functionCall.id, so the model sees (and copies) \~500-char ids
* [#8547](https://github.com/maximhq/bifrost/issues/8547) - \[Bug]: Abandoned shared OAuth MCP installs leave oauth\_configs rows pending forever
* [#8549](https://github.com/maximhq/bifrost/issues/8549) - \[Bug]: thinking blocks bridged from Chat Completions reasoning\_content get a synthetic brid\_ signature

## 🐙 Closed GitHub Issues (cont. 1)

* [#8550](https://github.com/maximhq/bifrost/issues/8550) - \[Bug]: Bedrock invoke-with-response-stream reports stop_reason: "end_turn" for tool-use turns
* [#8594](https://github.com/maximhq/bifrost/issues/8594) - \[Feature]: Export filtered logs to CSV from the Logs page
* [#8759](https://github.com/maximhq/bifrost/issues/8759) - \[Bug]: GET /v1/models omits models from a paginated provider in aggregate listings
* [#8765](https://github.com/maximhq/bifrost/issues/8765) - \[Bug]: Bedrock datasheet rows without model\_parameters make compat drop all sampling params and substitute the model default max\_tokens
* [#8801](https://github.com/maximhq/bifrost/issues/8801) - \[Bug]: Bedrock: a tool message with one text block renders as text, but the same content as a string renders as json, which breaks prompt caching across turns
* [#8824](https://github.com/maximhq/bifrost/issues/8824) - \[Bug]: framework/logstore no longer builds with CGO\_ENABLED=0
* [#8934](https://github.com/maximhq/bifrost/issues/8934) - \[Bug]: OpenAI-compatible chat streams drop chunks whose delta carries only extra\_content
* [#8963](https://github.com/maximhq/bifrost/issues/8963) - \[Bug]: Bedrock stream dropped mid-response reaches Anthropic clients as invalid\_request\_error
* [#8970](https://github.com/maximhq/bifrost/issues/8970) - \[Bug]: Bedrock returns HTTP 400 when it can't connect to the provider

Core

1.14.1
