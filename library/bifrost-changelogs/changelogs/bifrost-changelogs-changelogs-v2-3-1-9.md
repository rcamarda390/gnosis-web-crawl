---
title: "v2.3.1: 🐙 Closed GitHub Issues (cont. 6)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🐙 Closed GitHub Issues (cont. 6)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-8.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🐙 Closed GitHub Issues (cont. 6).

## 🐙 Closed GitHub Issues (cont. 6)

* fix: Agent Gateway requests honor destination permissions and credential boundaries
* chore: upgraded core to v1.13.0 and framework to v1.10.0
* \[feat]: stamp the resolved virtual key's metadata on the request context for logging [@jimseiwert](https://github.com/jimseiwert)

jsonparser

1.6.11

* chore: upgraded core to v1.13.0 and framework to v1.10.0

logging

1.10.0

* feat: passthrough calls are stored as parsed conversations under their inferred request type, including non-text routes and multipart uploads
* fix: SQLite busy and locked batches are retried whole instead of row by row
* chore: upgraded core to v1.13.0 and framework to v1.10.0
* \[feat]: snapshot virtual key metadata onto log metadata; the key's values override request-supplied entries [@jimseiwert](https://github.com/jimseiwert)

maxim

1.7.11

* feat: completed-trace adapter for A2A operations
* chore: upgraded core to v1.13.0 and framework to v1.10.0

mocker

1.6.11

* chore: upgraded core to v1.13.0 and framework to v1.10.0

modelcatalogresolver

1.1.11

* chore: upgraded core to v1.13.0 and framework to v1.10.0

otel

1.6.1

* feat: A2A spans export request and response bodies and stream updates
* chore: upgraded core to v1.13.0 and framework to v1.10.0

prompts

1.1.11

* chore: upgraded core to v1.13.0 and framework to v1.10.0

routing

1.2.1

* chore: upgraded core to v1.13.0 and framework to v1.10.0

semanticcache

1.7.1

* chore: upgraded core to v1.13.0 and framework to v1.10.0

telemetry

1.9.1

* feat: A2A operation metrics export
* chore: upgraded core to v1.13.0 and framework to v1.10.0

## 🐞 Fixed

* Active Requests Gauge - bifrost_active_requests no longer drifts upward when clients cancel streaming requests before the stream starts (for example HTTP 499 while waiting for upstream headers), or when a plugin rejects a streaming request. Each request now holds at most one slot and releases it exactly once, so dashboards and alerts built on the inflated value will see lower, correct numbers
