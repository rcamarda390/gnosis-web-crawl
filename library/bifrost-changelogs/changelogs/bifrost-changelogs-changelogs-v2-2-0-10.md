---
title: "v2.2.0: 🐙 Closed GitHub Issues"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-9.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-11.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues.

## 🐙 Closed GitHub Issues

* [#6033](https://github.com/maximhq/bifrost/issues/6033) - Helm chart: mcp.clientConfigs\[].perUserHeaderKeys not rendered into config.json
* [#6778](https://github.com/maximhq/bifrost/issues/6778) - opencode-zen Anthropic endpoint fails, zen upstream doesn't support /v1/responses
* [#6782](https://github.com/maximhq/bifrost/issues/6782) - Azure Fireworks/Foundry models capped at 4096 output tokens on Responses + Anthropic ingress (chat completions is not); truncation reported as end\_turn
* [#6825](https://github.com/maximhq/bifrost/issues/6825) - Bedrock provider silently drops Anthropic compaction (compact\_20260112), capability matrix says supported, but Claude egress is Converse-only
* [#6966](https://github.com/maximhq/bifrost/issues/6966) - fallbacks silently re-target the primary provider for image edit / variation requests
* [#6967](https://github.com/maximhq/bifrost/issues/6967) - shouldContinueWithFallbacks nil-derefs BifrostError.Error, crashing the process on a plugin-returned error
* [#6972](https://github.com/maximhq/bifrost/issues/6972) - abandoned-request billing is a \~50% coin flip when a client disconnects mid-request
* [#6973](https://github.com/maximhq/bifrost/issues/6973) - provider response headers leak across fallback boundaries (clearCtxForFallback misses ProviderResponseHeaders)
* [#7003](https://github.com/maximhq/bifrost/issues/7003) - Bedrock Converse assigns duplicate default name "document" to untitled document blocks, ValidationException
* [#7032](https://github.com/maximhq/bifrost/issues/7032) - Gemini image-generation output (inlineData) silently dropped on /v1/chat/completions, both unary and streaming
* [#7034](https://github.com/maximhq/bifrost/issues/7034) - default_request_timeout_in_seconds and stream_idle_timeout_in_seconds do not fire while waiting for response headers, a silent upstream blocks the request until the upstream closes, and the fallback is never used

## 🐙 Closed GitHub Issues (cont. 1)

* [#7035](https://github.com/maximhq/bifrost/issues/7035) - upstream retries continue after the client has disconnected, and go past max_retries, one abandoned request produced 10 upstream attempts over \~20 minutes
* [#7048](https://github.com/maximhq/bifrost/issues/7048) - Compat namespace flattening creates duplicate tool names for DeepSeek 4.1 Flash
* [#7065](https://github.com/maximhq/bifrost/issues/7065) - Bedrock Mantle chat streaming drops trailing usage after finish\_reason
* [#7072](https://github.com/maximhq/bifrost/issues/7072) - Bedrock Converse drops text-format document bytes, DocumentSource "must set one of the following keys: bytes, s3Location" (v1 to v2 regression)
* [#7074](https://github.com/maximhq/bifrost/issues/7074) - openai.gpt-oss-120b via Bedrock Responses API mistags replayed history as output\_text instead of input\_text, breaks multi-turn Claude Code sessions
* [#7098](https://github.com/maximhq/bifrost/issues/7098) - ClickHouse logs store: retention cleaner runs one ALTER TABLE ... DELETE mutation per 100 rows and fills replica disks
* [#7099](https://github.com/maximhq/bifrost/issues/7099) - UsageTracker cleanup races the periodic rate-limit dump during shutdown
* [#7108](https://github.com/maximhq/bifrost/issues/7108) - Custom-provider streaming never terminates when the upstream omits \[DONE] (heartbeats mask stream\_idle\_timeout\_in\_seconds)
* [#7120](https://github.com/maximhq/bifrost/issues/7120) - Provider response-header filter ignores IsSensitiveHeader, forwarding credential-named headers to inference callers
* [#7143](https://github.com/maximhq/bifrost/issues/7143) - does\_not\_send\_done\_marker drops trailing Chat Completions usage and records zero cost
* [#7144](https://github.com/maximhq/bifrost/issues/7144) - Chat Completions streaming raw\_response omits usage-only and finish-only SSE frames
