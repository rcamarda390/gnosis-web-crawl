---
title: "v2.9.1: 🐙 Closed GitHub Issues"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.9.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.9.1: 🐙 Closed GitHub Issues."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-1.md
---

# v2.9.1

> Source: https://docs.getbifrost.ai/changelogs/v2.9.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.9.1: 🐙 Closed GitHub Issues.

## 🐙 Closed GitHub Issues

* [#10649](https://github.com/maximhq/bifrost/issues/10649) - v2.6.0 blocks Bedrock through a VPC endpoint (private DNS) by default, and the release notes don't list it as a breaking change

Core

1.20.0

* feat: code mode tells the model which code mode servers it can reach, with a one-line hint in the system message or instructions and a server catalogue in the listToolFiles description built from each MCP client's description; a code mode server called as a direct tool now gets guidance instead of ending the request
* fix: Vertex passthrough on the meta and openai publisher Responses paths (Muse, GPT-6) now parses usage with the OpenAI parsers, so logs record tokens, cache reads/writes and cost
* fix: added a neutral reasoning.block\_binding field so /v1/responses, /v1/chat/completions, the Go SDK and Bedrock Converse callers can set Anthropic's prefix\_mismatch\_behavior; the drop\_block retry is skipped when the thinking type takes no binding (disabled, between\_tools)
* fix: raw response capture on the Anthropic stream keeps the message\_delta frame
* fix: /bedrock InvokeModel routes forward Claude Code auto-mode safeguards and return stop\_details and safeguard\_results; guardrail blocks report end\_turn instead of refusal, and unary stop reasons translate max\_output\_tokens and content\_filter like the stream does
* fix: Bedrock logs a one-time warning when a request is blocked because the endpoint resolves to a private IP and network\_config.allow\_private\_network is off (thanks [@Zeming-Yuan](https://github.com/Zeming-Yuan)!)
* fix: the Bedrock Converse stream metadata event now includes metrics.latencyMs

Framework

1.17.0

## 🐙 Closed GitHub Issues (cont. 1)

* feat: MCP clients accept a description, stored in a new config\_mcp\_clients.description column (migration add\_mcp\_client\_description\_column)
* fix: log rows are serialized when queued and drop their parsed payloads, so the logging write queue holds only serialized bytes
* fix: passthrough log parsing reads Vertex meta and openai publisher Responses bodies as OpenAI Responses
* chore: upgraded core to v1.20.0

compat

0.5.11

* chore: upgraded core to v1.20.0 and framework to v1.17.0

governance

1.12.7

* chore: upgraded core to v1.20.0 and framework to v1.17.0

jsonparser

1.6.22

* chore: upgraded core to v1.20.0 and framework to v1.17.0

logging

1.13.3

* fix: the async writer serializes rows when queued, caps the write queue by max\_batch\_bytes and splits Postgres inserts by size, fixing out-of-memory crashes on large requests
* chore: upgraded core to v1.20.0 and framework to v1.17.0

maxim

1.7.22

* chore: upgraded core to v1.20.0 and framework to v1.17.0

mocker

1.6.22

* chore: upgraded core to v1.20.0 and framework to v1.17.0

modelcatalogresolver

1.1.22

* chore: upgraded core to v1.20.0 and framework to v1.17.0

otel

1.7.1

* chore: upgraded core to v1.20.0 and framework to v1.17.0

prompts

1.1.22

* chore: upgraded core to v1.20.0 and framework to v1.17.0

routing

1.4.4

* chore: upgraded core to v1.20.0 and framework to v1.17.0

semanticcache

1.7.12

* chore: upgraded core to v1.20.0 and framework to v1.17.0

telemetry

1.9.12

* chore: upgraded core to v1.20.0 and framework to v1.17.0
