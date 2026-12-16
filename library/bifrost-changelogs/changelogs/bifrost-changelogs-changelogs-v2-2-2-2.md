---
title: "v2.2.2: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.2.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.2: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-2-3.md
---

# v2.2.2

> Source: https://docs.getbifrost.ai/changelogs/v2.2.2.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.2: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Web Search Source Names - Responses web search API sources keep their name and no longer emit an empty url (thanks [@g-yixuan](https://github.com/g-yixuan)!)
* Grok 4.7 xhigh Reasoning - xhigh reasoning effort is no longer downgraded to high (thanks [@nettee](https://github.com/nettee)!)
* Allow-All Provider Access - Virtual keys that allow every provider now list models from, and route to, every configured provider. The governance routing log names providers excluded for having no weight
* OpenAI Chat Stream Framing - Bundled raw finish and usage frames on the OpenAI chat stream passthrough each get their own data: prefix
* Responses Deep Copy - DeepCopyResponsesMessage now deep copies cache controls, provider-native parts, computer/MCP/code-interpreter tool fields and annotations, so copies no longer share pointers with the original
* Request Preparation Performance - Responses requests are decoded once instead of several times, and the compat plugin clones only the fields it writes (thanks [@G-XD](https://github.com/G-XD)!)

## 🗄️ Database Migrations

* No new database migrations in this release.

## 🐙 Closed GitHub Issues

* [#7223](https://github.com/maximhq/bifrost/issues/7223) - MCP client HTTP transport ignores HTTP\_PROXY/HTTPS\_PROXY and fails on any deployment behind an egress proxy
* [#7336](https://github.com/maximhq/bifrost/issues/7336) - Bedrock InvokeModel drops message-level cache\_control when any historical message content is a JSON string
* [#7356](https://github.com/maximhq/bifrost/issues/7356) - Responses web search API source name is dropped during round-trip
* [#7402](https://github.com/maximhq/bifrost/issues/7402) - Grok 4.7 xhigh reasoning effort is silently downgraded to high
* [#7411](https://github.com/maximhq/bifrost/issues/7411) - Redundant JSON decoding in Responses request preparation
* [#7425](https://github.com/maximhq/bifrost/issues/7425) - Responses: {"type":"computer"} is rewritten to computer_use_preview, breaking GPT-6 Astra / GPT-5.6 computer use

Core

1.10.1

## 🐙 Closed GitHub Issues (cont. 1)

* feat: typesafe provider, /v1/decisions endpoint, and decision emulation via forced tool-calling for providers without native decision support
* feat: provider-level session affinity through the SessionAffinity seam, bound on request outcome
* feat: Claude Opus 5.5 computer\_toolset\_20260801 support with toolset\_name round-trip, and disabled-thinking/forced-tool-choice gating overridable from the datasheet
* feat: safeguards/safeguard\_results passthrough for Claude Code auto-mode on direct Anthropic, stripped elsewhere; raw carrier for unknown Anthropic stream events
* fix: rewrite tool-schema regex NUL escapes and lookarounds for Moonshot and DeepSeek models only
* fix: strip Anthropic billing header at ingress and restore it only for Anthropic-family attempts
* fix: honor HTTP\_PROXY/HTTPS\_PROXY/NO\_PROXY for MCP connections with a pre-proxy link-local guard
* fix: stop rewriting OpenAI computer tool to computer\_use\_preview (thanks [@abhishekgahlot2](https://github.com/abhishekgahlot2)!)
* fix: linear StripEmptyThinkingBlocks and beta-header gating without full body decode
* fix: strip Bedrock cachePoint markers copy-on-write for non-Bedrock providers, preserved for fallbacks
* fix: Bedrock tool results with empty-string JSON keys sent as text
* fix: deep copy extended Responses fields in DeepCopyResponsesMessage
* fix: frame bundled OpenAI chat stream raw frames with a data prefix each
* fix: stream errors after startup events (response.created, in\_progress, empty role delta) now reach retry and fallback for OpenAI models on every host (OpenAI, Bedrock, Bedrock Mantle, Vertex, custom providers), not only Azure; an overloaded stream no longer reaches the client as an error when a fallback is configured
* \[perf]: avoid redundant JSON decoding in Responses request preparation
* \[fix]: preserve xhigh reasoning effort for Grok 4.7 [@nettee](https://github.com/nettee)
