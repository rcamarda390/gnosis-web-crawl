---
title: "v2.3.1: 🐙 Closed GitHub Issues (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🐙 Closed GitHub Issues (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-9.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🐙 Closed GitHub Issues (cont. 4).

## 🐙 Closed GitHub Issues (cont. 4)

* fix: OpenAI tool\_search\_call / tool\_search\_output items reach /anthropic clients - a client-executed search becomes a tool\_use for the client's own search function, a hosted search becomes server\_tool\_use plus tool\_search\_tool\_result
* fix: deferred tools on OpenAI gpt-5.4+ (and Azure / Bedrock gpt) get the tool\_search OpenAI requires instead of a 400 - a client search function (Claude Code's ToolSearch) becomes a client-executed tool\_search with its history replayed as tool\_search\_call / tool\_search\_output, otherwise the hosted tool\_search is added
* feat: gateway-run tool search for deferred tools on models with no tool search of their own (Gemini, older GPT, Bedrock non-Claude, ...) - the deferred tools are held back behind a bifrost\_tool\_search function that Bifrost resolves in the gateway (select: or BM25), at most 3 model calls per request (non-streaming)
* feat: the gateway-run tool search also serves streaming Responses requests, splicing the search turns into one client stream
* fix: preserve xhigh reasoning effort for OpenAI-compatible destinations (vLLM, Ollama, SGL, and custom providers) instead of rewriting it to high using OpenAI model-name rules [@pranavthakur0-0](https://github.com/pranavthakur0-0)

Framework

1.10.0

## 🐙 Closed GitHub Issues (cont. 5)

* feat: openapimcp package synthesizes an MCP server from an OpenAPI document, and the config store persists openapi\_config
* feat: passthroughparse package parses passthrough bodies into typed requests, rebuilds streamed responses, summarizes multipart uploads and infers the request type; streaming exports its chat and Responses message builders
* feat: rssfeed package and rss\_feeds config store table
* feat: extra\_fields\_placement client setting
* feat: Vertex use\_session\_routing key column
* feat: W3C tracestate extraction and A2A observability exports
* fix: oauth2\_server\_config.allowed\_redirect\_uris syncs from config.json and accepts a bare \*
* fix: Agent Gateway and skills marketplaces require explicit public URLs, and agent registrations carry destination policy
* fix: config.json MCP clients keep their derived endpoint\_slug on re-sync
* fix: provider key enabled from config.json persists without re-syncing UI-edited keys
* fix: migrations wait for a live concurrent index build, and logstore upgrade migrations no longer stall behind old replicas
* fix: OAuth token endpoint rejections are classified by error code
* fix: throughput counts only inference requests
* fix: ClickHouse A2A cleanup and correlation no longer issue needless mutations or load payload columns
* fix: SQLite busy and locked log batches are retried whole
* fix: custom providers with no keys no longer claim every model in the model catalog
* chore: upgraded core to v1.13.0 and Go to 1.27.2
  \[feat]: virtual key list filters by metadata key/value pairs and search matches metadata [@jimseiwert](https://github.com/jimseiwert)
  \[feat]: virtual keys carry custom key/value metadata (validated, migrated, included in the config hash only when set) [@jimseiwert](https://github.com/jimseiwert)

compat

0.5.0

* feat: decision emulation defers to native Azure and Databricks decision support
* chore: upgraded core to v1.13.0 and framework to v1.10.0

governance

1.10.0
