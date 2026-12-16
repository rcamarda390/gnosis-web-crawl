---
title: "v2.4.0: 🐙 Closed GitHub Issues (cont. 8)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐙 Closed GitHub Issues (cont. 8)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-10.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐙 Closed GitHub Issues (cont. 8).

## 🐙 Closed GitHub Issues (cont. 8)

* feat: relay logs with metadata, route-matched headers and, with content logging on, streamed response bodies
* feat: MCP prompt and resource reads are logged, and tool logs keep output schemas, titles, icons and multimodal results
* feat: Warp topics are written to the log store as requests are indexed, and dead topic rows and deleted logs are pruned
* feat: OpenAI decisions log conversation items and JSON parts
* fix: multi-turn MCP code-mode requests keep upstream and overhead latency across turns, and each attempt of a multi-attempt request gets its own figures
* fix: passthrough logs record the served service tier
* fix: realtime turn lifecycles and upstream errors are logged correctly
* chore: upgraded core to v1.14.0 and framework to v1.11.0

maxim

1.7.14

* chore: upgraded core to v1.14.0 and framework to v1.11.0

mocker

1.6.14

* chore: upgraded core to v1.14.0 and framework to v1.11.0

modelcatalogresolver

1.1.14

* feat: resolves models on the new /azure integration routes
* chore: upgraded core to v1.14.0 and framework to v1.11.0

otel

1.6.4

* feat: relay spans export with relay name, method and route attributes, and relay metrics
* chore: upgraded core to v1.14.0 and framework to v1.11.0

prompts

1.1.14

* chore: upgraded core to v1.14.0 and framework to v1.11.0

routing

1.2.4

* fix: complexity classification is skipped when other rule conditions already decide the outcome
* fix: embeddings fall back to single-text requests when a batch is refused, and warmup failure messages are correct when a fallback is set
* chore: upgraded core to v1.14.0 and framework to v1.11.0

semanticcache

1.7.4

* chore: upgraded core to v1.14.0 and framework to v1.11.0

telemetry

1.9.4

* fix: bifrost\_overhead\_latency\_microseconds is emitted for requests served over HTTP
* feat: relay request metrics, and MCP prompt and resource reads are counted under their MCP metrics
* chore: upgraded core to v1.14.0 and framework to v1.11.0
