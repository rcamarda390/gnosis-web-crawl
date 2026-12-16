---
title: "v2.6.0: 🗄️ Database Migrations (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🗄️ Database Migrations (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-9.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🗄️ Database Migrations (cont. 3).

## 🗄️ Database Migrations (cont. 3)

* logs\_tune\_retention\_autovacuum - Sets autovacuum_vacuum_scale_factor=0.01 and autovacuum_vacuum_threshold=10000 on the Postgres retention tables. Reversible: rolls back by resetting the options.

All new migrations add tables, nullable columns or indexes and never rewrite existing rows, so they are safe for a rolling deploy.

## 🐙 Closed GitHub Issues

* [#123](https://github.com/maximhq/bifrost/issues/123) - Files API Support
* [#3770](https://github.com/maximhq/bifrost/issues/3770) - Propagate x-bf-dim-\* headers to all spans in a trace, not just the root HTTP span
* [#4965](https://github.com/maximhq/bifrost/issues/4965) - \[Bug]: Bedrock never activates fine-grained-tool-streaming - tool.eager\_input\_streaming is silently dropped
* [#5272](https://github.com/maximhq/bifrost/issues/5272) - \[Bug] Bedrock provider ignores Helm network\_config.base\_url (and AWS\_ENDPOINT\_URL\_\*), falls back to default public runtime URL
* [#5354](https://github.com/maximhq/bifrost/issues/5354) - \[Bug]: Anthropic streaming usage double-counts cache-read tokens (\~2× prompt\_tokens inflation)
* [#5510](https://github.com/maximhq/bifrost/issues/5510) - \[Bug]: Anthropic passthrough double-counts cache-read tokens for Kimi-compatible streams
* [#5792](https://github.com/maximhq/bifrost/issues/5792) - \[Bug]: Anthropic passthrough rejects bare (unprefixed) Claude Code model names with "could not auto resolve a provider"
* [#6406](https://github.com/maximhq/bifrost/issues/6406) - Vertex: prompt cache mostly misses because messages is serialized before system/tools
* [#6815](https://github.com/maximhq/bifrost/issues/6815) - \[Feature]: forward x-opencode-session on opencode requests
* [#7963](https://github.com/maximhq/bifrost/issues/7963) - \[Feature]: Claude Code gateway sign-in (/login → Cloud gateway) for Bifrost
* [#8073](https://github.com/maximhq/bifrost/issues/8073) - Custom model-parameters rows stop applying after the background model-parameters URL sync
* [#8094](https://github.com/maximhq/bifrost/issues/8094) - \[Bug]: Provider config hash is non-deterministic when maps have 2+ entries; API-added keys dropped on restart
* [#8467](https://github.com/maximhq/bifrost/issues/8467) - \[Bug]: ElevenLabs Scribe is blocked by wildcard virtual-key permissions despite appearing in Models

## 🐙 Closed GitHub Issues (cont. 1)

* [#8976](https://github.com/maximhq/bifrost/issues/8976) - \[Bug]: /bedrock/model/{id}/invoke drops tool\_reference blocks inside tool\_result, so deferred tools are never expanded
* [#9276](https://github.com/maximhq/bifrost/issues/9276) - \[Feature]: Add Kimchi as a first-class provider
* [#9579](https://github.com/maximhq/bifrost/issues/9579) - \[Bug]: bifrost\_upstream\_latency\_seconds includes provider queue wait
* [#9591](https://github.com/maximhq/bifrost/issues/9591) - \[Bug]: /anthropic/v1/messages injects web\_search\_tool\_result after a deferred server\_tool\_use, so the mixed-tool continuation 400s (tool\_use without tool\_result)
* [#9721](https://github.com/maximhq/bifrost/issues/9721) - \[Bug]: Anthropic→OpenAI conversion drops role on messages containing mcp\_tool\_use/mcp\_tool\_result blocks, causing 400 from all OpenAI-compatible providers
* [#9731](https://github.com/maximhq/bifrost/issues/9731) - Mistral: every reasoning\_effort is rewritten to "high" (Mistral now accepts low…max per model)
* [#9788](https://github.com/maximhq/bifrost/issues/9788) - \[Bug]: ElevenLabs speech with\_timestamps returns null char\_start\_times\_ms / char\_end\_times\_ms
* [#9846](https://github.com/maximhq/bifrost/issues/9846) - \[Feature]: Add option to show stop reason as a column.
* [#10026](https://github.com/maximhq/bifrost/issues/10026) - \[Bug]: prompt\_cache auto\_inject checks r.Model, not the canonical model
* [#10132](https://github.com/maximhq/bifrost/issues/10132) - \[Bug]: Updating the budget of a config.json virtual key fails with "invalid reset duration format: "

Core

1.16.0
