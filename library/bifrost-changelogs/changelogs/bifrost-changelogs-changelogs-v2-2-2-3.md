---
title: "v2.2.2: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.2.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.2: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-2-2.md
---

# v2.2.2

> Source: https://docs.getbifrost.ai/changelogs/v2.2.2.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.2: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* \[fix]: Bedrock InvokeModel keeps cache\_control when any message's content is a plain string. BedrockMessage.Content is typed as content blocks, so one bare string anywhere in messages\[] failed the standard unmarshal and diverted the whole request into the AI21 string fallback, which rebuilt the messages without calling applyMessageContentCacheControl. Every cache\_control in the request was dropped rather than only the one on the string message, so prompt caching went off silently with just the system cachePoint surviving. The fallback now makes the same translation the standard path does [@basil-k-aji-dev](https://github.com/basil-k-aji-dev)
* \[fix]: web search action sources round-trip their name and no longer fabricate an empty url. OpenAI Responses web search can return specialized API sources ({"type":"api","name":"oai-weather"}) that carry a name and no URL; the typed source schema only modeled type and a required url, so decode dropped name and re-encode emitted "url":"", and the OpenAI request-side source sanitization rebuilt sources without name. url is now omitempty and name survives both the schema round-trip and the sanitization path [@g-yixuan](https://github.com/g-yixuan)

Framework

1.7.3

* feat: decision request pricing and "decisions" usage type in the datasheet
* chore: upgraded core to v1.10.0
* fix: replace streaming gate replay-buffer size accounting with cached zero-marshal estimates (eliminates per-chunk MarshalJSON on the full-hold path)

compat

0.3.2

* fix: Bedrock cachePoint handling moved to core dispatch; plugin no longer mutates the shared request
* fix: clone only Reasoning, ToolChoice and Tools in PreLLMHook
* chore: upgraded core to v1.10.0 and framework to v1.7.3

governance

1.8.2

* fix: allow-all virtual keys list and route every configured provider
* fix: routing log names providers excluded for having no weight
* chore: upgraded core to v1.10.0 and framework to v1.7.3

jsonparser

1.6.5

## 🐙 Closed GitHub Issues (cont. 3)

* chore: upgraded core to v1.10.0 and framework to v1.7.3

logging

1.8.2

* feat: log decision requests with usage, cost and answers
* chore: upgraded core to v1.10.0 and framework to v1.7.3

maxim

1.7.5

* chore: upgraded core to v1.10.0 and framework to v1.7.3

mocker

1.6.5

* chore: upgraded core to v1.10.0 and framework to v1.7.3

modelcatalogresolver

1.1.5

* chore: upgraded core to v1.10.0 and framework to v1.7.3

otel

1.5.5

* chore: upgraded core to v1.10.0 and framework to v1.7.3

prompts

1.1.5

* chore: upgraded core to v1.10.0 and framework to v1.7.3

routing

1.1.2

* chore: complexity routing session keys built through the shared session-state builder
* chore: upgraded core to v1.10.0 and framework to v1.7.3

semanticcache

1.6.5

* chore: upgraded core to v1.10.0 and framework to v1.7.3

telemetry

1.8.1

* chore: shared label-value splice helper for metric labels
* chore: upgraded core to v1.10.0 and framework to v1.7.3
