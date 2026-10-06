---
title: "Latency & Overhead Breakdown: Conversion"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/latency-breakdown.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Latency & Overhead Breakdown: Conversion."
relates_to: ["bifrost-features-observability-latency-breakdown", "bifrost-features-observability-latency-breakdown-3"]
---

# Latency & Overhead Breakdown

> Source: https://docs.getbifrost.ai/features/observability/latency-breakdown.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Latency & Overhead Breakdown: Conversion.

## Conversion

Translating between Bifrost's unified schema and a provider's native shape.

| Name | What it measures |
| - | - |
| Schema conversion | Mapping the unified request/response to and from the provider's native format |
| Stream convert (inbound) | Per-chunk mapping of provider chunks into the unified shape (streaming only) |
| Stream convert (outbound) | Per-chunk mapping of unified chunks into the client's shape (streaming only) |

## Plugins

Time spent inside each configured plugin's hooks. One row per plugin, shown by the plugin's name (for example, **Enterprise Governance**, **Semantic Cache**, **OpenTelemetry**), collapsing that plugin's individual hook phases (pre-hook, post-hook) into a single row. Any plugin you configure appears here automatically.

## Middleware

HTTP transport authentication and access control, run before the request enters the core pipeline.

| Name | What it measures |
| - | - |
| API | API-key validation |
| SCIM | SCIM identity resolution |
| Auth | Session / access-control checks |

## Key selection

Choosing which provider API key to use for the request.

| Name | What it measures |
| - | - |
| Key selection | The weighted pick of a specific key from the pool |
| Key pool | Locating the key pool for the resolved provider |

<Note>
  **Key pool** and **Key selection** are merged into a single **Key selection** row in the drill-down, since both are steps of choosing the key.
</Note>

## Processing

The internal request pipeline: the glue that moves a request through the core, across worker goroutines, and back.

| Name | What it measures |
| - | - |
| Request setup | Publishing the model catalog to context and staging the pre-request hook |
| Pre-hooks | The LLM pre-hook pipeline loop around the per-plugin spans |
| Post-hooks | The LLM post-hook pipeline loop around the per-plugin spans |
| Worker setup | Per-attempt field re-read and setup after a worker dequeues the request |
| Worker handoff | The goroutine-hop latency from the worker back to the caller |
| Queue wait | Time the request waits in the provider queue before a worker picks it up |
| Attribute population | Writing prompt and message attributes onto the LLM call span |

## Networking

Handling the request between the client, the gateway, and the provider.

| Name | What it measures |
| - | - |
| Request context building | Building the request-scoped context at the HTTP edge |
| Response headers | Writing routed-identity and upstream headers onto the HTTP response |
| Request signing | Signing the upstream request (for example, AWS SigV4 for Bedrock) |
| Credential fetch | Fetching provider credentials (for example, a Vertex or Bedrock token) |
| Response read | Reading and finalizing the provider's HTTP response, including header extraction |
| Provider processing | The provider's server-side handling not covered by a more specific row (a residual, see below) |

## Client delivery

Streaming egress: sending chunks back to the client over the response socket.

| Name | What it measures |
| - | - |
| Client write | Writing streamed chunks back to the client |

## Miscellaneous

| Name | What it measures |
| - | - |
| Miscellaneous | Small glue work that sits on no dedicated span: field re-reads, validation, MCP tool merge, channel-message setup |
| Residual | Overhead not attributed to any single phase, mostly time spent passing the request between pipeline stages (a residual, see below) |

***
