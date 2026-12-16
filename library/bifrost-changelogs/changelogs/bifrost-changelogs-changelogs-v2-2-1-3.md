---
title: "v2.2.1: 🐞 Fixed (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐞 Fixed (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-4.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐞 Fixed (cont. 3).

## 🐞 Fixed (cont. 3)

* Anthropic container Param Dropped - The string-form container param on /anthropic/v1/messages was silently dropped, so container reuse provisioned a fresh container every time; it is now carried through the round trip (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* Responses API Finish Reason Missing From OTEL Spans - gen_ai.response.finish_reason / finish_reasons are now emitted on the llm.call span for /v1/responses requests, so refusals are visible to OTEL consumers, matching the chat path (thanks [@bkfl-notai](https://github.com/bkfl-notai)!)
* Cohere Fallback Response Shape - The Cohere-compatible route returned the raw Bifrost normalized response when a fallback served the request from a non-Cohere provider, which the Cohere SDK failed to parse; responses are now converted to the Cohere v2 shape (message, finish_reason)
* Skill Serving Race - Fixed a race condition in the skill serving handler
* Log and Dashboard Label Truncation - Long model and provider labels in the logs table and dashboard charts truncate from the start so the distinctive suffix stays visible, the logs model column is wider, the search field border and icon spacing are cleaned up, and key picker options are keyed by id so duplicate labels stop highlighting together

## 🗄️ Database Migrations

* migrate\_vk\_standalone\_limits\_to\_model\_configs - Consolidates virtual key standalone budgets and rate limits into VK-scoped model configs: standalone budgets are re-pointed to the VK's top-level model config (created if missing, usage preserved), orphaned duplicate UUID rate-limit rows created by the UI are deleted with the model config re-pointed to the canonical config.json row, and vk.rate_limit_id is cleared.

## 🐙 Closed GitHub Issues

* [#123](https://github.com/maximhq/bifrost/issues/123) - Files API Support
* [#5707](https://github.com/maximhq/bifrost/issues/5707) - string-form container param on /anthropic/v1/messages is silently dropped - container reuse provisions a fresh container
* [#7204](https://github.com/maximhq/bifrost/issues/7204) - Responses API path never sets gen\_ai.response.finish\_reason in OTEL traces (refusals invisible to observability)
* [#7287](https://github.com/maximhq/bifrost/issues/7287) - Gemini 3.1 Flash-Lite minimal thinking is silently promoted to low
* [#7294](https://github.com/maximhq/bifrost/issues/7294) - Streaming chat chunks emit empty reasoning/message fields on every content delta, causing repeated thinking blocks
* [#7308](https://github.com/maximhq/bifrost/issues/7308) - non-streaming caller hangs forever - worker keeps a ctx.Done() arm on a claimed delivery send (regression from #6972)

Core

1.9.1
