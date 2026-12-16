---
title: "v2.1.1: 🐙 Closed GitHub Issues"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.1: 🐙 Closed GitHub Issues."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-1.md
---

# v2.1.1

> Source: https://docs.getbifrost.ai/changelogs/v2.1.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.1: 🐙 Closed GitHub Issues.

## 🐙 Closed GitHub Issues

* [#5661](https://github.com/maximhq/bifrost/issues/5661) - Anthropic document blocks are dropped from Bedrock tool results
* [#6974](https://github.com/maximhq/bifrost/issues/6974) - Streaming first-chunk peek and drain wait ignore context, pinning workers for up to stream\_idle\_timeout

Core

1.8.6

\[fix]: preserve documents in Bedrock tool results [@michaeldunn9](https://github.com/michaeldunn9)

* feat: Claude Cowork proxy support: claude-cowork user agents resolve to the Claude Cowork app, and Anthropic text documents sent as base64 data URLs (text/*, JSON) are decoded into text document sources on the chat and Responses paths
* fix: CheckFirstStreamChunkForError observes the request context while waiting for the first chunk, returning 499 on cancel and 504 on deadline instead of blocking the worker until the stream idle timeout

Framework

1.6.2

* feat: add framework/overhead package computing the per-component overhead breakdown from completed trace spans, extracted from the logging plugin so the telemetry and OTel exporters share it
* chore: bump google.golang.org/grpc to v1.83.2

compat

0.2.2

* chore: upgraded core to v1.8.6 and framework to v1.6.2

governance

1.7.2

* chore: add MCP gateway admission coverage for vk-mode, user-mode and session-mode JWT identities
* chore: upgraded core to v1.8.6 and framework to v1.6.2

jsonparser

1.6.2

* chore: upgraded core to v1.8.6

logging

1.7.2

* chore: overhead breakdown computation moved to the shared framework/overhead package
* chore: upgraded core to v1.8.6 and framework to v1.6.2

maxim

1.7.2

* chore: upgraded core to v1.8.6 and framework to v1.6.2

mocker

1.6.2

* chore: upgraded core to v1.8.6

modelcatalogresolver

1.1.2

* chore: upgraded core to v1.8.6 and framework to v1.6.2

otel

1.5.2

## 🐙 Closed GitHub Issues (cont. 1)

* feat: add opt-in bifrost_overhead_component_microseconds histogram behind overhead_breakdown_enabled, splitting overhead latency by the overhead_component attribute
* chore: upgraded core to v1.8.6 and framework to v1.6.2

prompts

1.1.2

* chore: upgraded core to v1.8.6 and framework to v1.6.2

routing

1.0.2

* chore: upgraded core to v1.8.6 and framework to v1.6.2

semanticcache

1.6.2

* chore: upgraded core to v1.8.6 and framework to v1.6.2

telemetry

1.6.2

* feat: add opt-in bifrost_overhead_component_microseconds histogram behind overhead_breakdown_enabled, splitting overhead latency by the overhead_component label
* chore: upgraded core to v1.8.6 and framework to v1.6.2
