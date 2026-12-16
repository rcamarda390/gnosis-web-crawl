---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 18)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 18)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-35.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-37.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 18).

## 🐙 Closed GitHub Issues (cont. 18)

* feat: bind files, batches, videos, containers and cached contents to the creating virtual key under every id form the provider accepts, behind enforce\_vk\_object\_ownership
* feat: require a model (or a provider-wide grant) for file-based batches under model-restricted virtual keys, following a custom provider's base type
* feat: team, business unit and customer access profile limit holders and permits; refuse an entity's own limits when a profile governs it
* feat: per-agent access checks with virtual-key agent grants and allow\_by\_default
* feat: bill live sessions per window without counting each window as a request, and evaluate live sidebands through pre-hooks without a model
* feat: let provider-injected MCP tools past client and request tool filters
* feat: stamp the virtual key's content-logging decision on the request and root span
* feat: serve Warp for signed-in users without an access profile
* feat: implement HTTPTransportResponseHeadersHook as a no-op
* fix: check every model a passthrough body names and refuse model-less passthrough under model-restricted keys
* fix: canonicalise model config keys across aliases, prefixes and casing
* fix: include the fallback index in billing dedup so fallback usage is billed
* fix: preserve team calendar alignment after restart
* fix: load balancer treats negative weights as 0
* fix: scope code-mode tool discovery to the request's grant
* fix: dump only changed budget and rate-limit rows
* chore: upgraded core to v1.12.0 and framework to v1.9.0

jsonparser

1.6.10

* feat: implement HTTPTransportResponseHeadersHook as a no-op that leaves response headers unchanged
* chore: upgraded core to v1.12.0 and framework to v1.9.0

logging

1.9.0

## 🐙 Closed GitHub Issues (cont. 19)

* feat: log A2A operations and stream events as agent log rows, with session grouping and raw capture
* feat: one log row per live session with transcript, delegations and costs; log live sideband attachments and record failed delegations without failing the session
* feat: log decision requests and answers in the list shape and record decision classifier calls in routing costs
* feat: store embedding request inputs in embedding\_input
* feat: carry tool\_usage through log serialization for repricing
* feat: store bifrost's cost breakdown for providers that ignore reported cost
* feat: log shell and apply\_patch items
* feat: merge load balancer attempt decisions into log metadata
* feat: honour the virtual key's content-logging decision in the log store and drop MCP arguments when content is disabled late
* feat: hand completed logs to the Warp log indexer
* feat: report cost recalculation progress to the background jobs list
* feat: export the cost breakdown on log spans
* feat: log refusal, content\_filter and safety stop reasons as model\_refusal errors
* feat: implement HTTPTransportResponseHeadersHook as a no-op
* fix: project custom and local shell tool calls into logged tool\_calls
* fix: add batch ID attribute to settlement spans
* fix: store binary log bodies as a size placeholder
* fix: persist evicted pending logs and update them when the response arrives
* fix: pause batch writes while a logstore migration holds its lock
* fix: retry transient batch write failures whole instead of falling back per row
* fix: page cost recalculation by keyset without per-page counts
* chore: upgraded core to v1.12.0 and framework to v1.9.0

maxim

1.7.10

* feat: implement HTTPTransportResponseHeadersHook as a no-op that leaves response headers unchanged
* chore: upgraded core to v1.12.0 and framework to v1.9.0

mocker

1.6.10
