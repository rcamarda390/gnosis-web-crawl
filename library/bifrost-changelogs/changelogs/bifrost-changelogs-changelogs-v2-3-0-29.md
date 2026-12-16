---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-28.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-30.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 3).

## 🐙 Closed GitHub Issues (cont. 3)

* [#7694](https://github.com/maximhq/bifrost/issues/7694) - \[Bug]: Gemini rejects tool results that contain $ref - JSON-object tool output is forwarded as structured function\_response.response
* [#7696](https://github.com/maximhq/bifrost/issues/7696) - \[Bug]: Bedrock guardrail selective evaluation is impossible - guardContent blocks silently stripped in canonical round-trip; guardrailConfig has no tagSuffix
* [#7720](https://github.com/maximhq/bifrost/issues/7720) - \[Bug]: Bifrost ignores "store": false in additionalModelRequestFields on the Bedrock Converse route, so store cannot be disabled for Azure
* [#7729](https://github.com/maximhq/bifrost/issues/7729) - \[Bug]: Bifrost replaces the reasoning item id when a Bedrock Converse request replays redactedContent, so Azure rejects it and Bifrost strips the reasoning
* [#7760](https://github.com/maximhq/bifrost/issues/7760) - ListAllModels returns duplicate and skipped models when a provider listing changes between pages
* [#7768](https://github.com/maximhq/bifrost/issues/7768) - \[Bug]: bare Claude model ids hoist thinking blocks on the Bedrock path
* [#7784](https://github.com/maximhq/bifrost/issues/7784) - \[MCP Library] Parlel - free people/companies/jobs/agents MCP
* [#7812](https://github.com/maximhq/bifrost/issues/7812) - \[Bug]: Gemini embeddings: taskType/title applied only to the first input of a batched /v1/embeddings request
* [#7819](https://github.com/maximhq/bifrost/issues/7819) - \[Bug]: Transcription cost ignores provider-reported usage.cost and per-second pricing is unreachable when input\_tokens > 0
* [#7826](https://github.com/maximhq/bifrost/issues/7826) - \[Bug]: Gemini and Vertex image and transcription requests lose ExtraParams on retry
* [#7843](https://github.com/maximhq/bifrost/issues/7843) - \[Bug]: Postgres log store batch inserts exceed the 65,535 bind-parameter limit, so full batches fall back to row-by-row inserts

## 🐙 Closed GitHub Issues (cont. 4)

* [#7915](https://github.com/maximhq/bifrost/issues/7915) - \[Bug]: Anthropic-compatible /anthropic/v1/messages returns wrong or non-standard error.type
* [#7920](https://github.com/maximhq/bifrost/issues/7920) - \[Bug]: Anthropic /v1/messages never reports stop\_reason "stop\_sequence" or the matched stop\_sequence
* [#7926](https://github.com/maximhq/bifrost/issues/7926) - \[Bug]: Gemini/Vertex drop function tools without input\_schema and mis-pair parallel tool results
* [#7990](https://github.com/maximhq/bifrost/issues/7990) - \[Bug]: Responses history gains logprobs: null, causing upstream 400
* [#8004](https://github.com/maximhq/bifrost/issues/8004) - \[MCP Library] Add: FXMacroData
* [#8153](https://github.com/maximhq/bifrost/issues/8153) - \[Bug]: Routing Tree silently truncates routing rules at 100
* [#8171](https://github.com/maximhq/bifrost/issues/8171) - \[Bug]: Routing Tree CEL parser splits and rewrites operators inside quoted string literals
* [#8195](https://github.com/maximhq/bifrost/issues/8195) - \[Bug]: Anthropic tool_result.is_error no longer reaches OpenAI Responses upstreams - the status: "incomplete" set by the Anthropic converter is cleared in ToOpenAIResponsesRequest
* [#8196](https://github.com/maximhq/bifrost/issues/8196) - \[Bug]: /v1/responses rejects multi-part assistant messages - output\_text is not mapped to text in ToChatMessages
* [#8205](https://github.com/maximhq/bifrost/issues/8205) - \[Bug]: ClickHouse log list returns full input histories
* [#8207](https://github.com/maximhq/bifrost/issues/8207) - \[Bug]: Anthropic tool\_addition / tool\_removal blocks lose their tool object in the Responses conversion
* [#8212](https://github.com/maximhq/bifrost/issues/8212) - \[Bug]: Log retention changes do not update the running cleaner
* [#8215](https://github.com/maximhq/bifrost/issues/8215) - \[Bug]: DeepCopyChatMessage drops cache\_control, citations, prompt\_cache\_breakpoint and cachePoint on chat content blocks
