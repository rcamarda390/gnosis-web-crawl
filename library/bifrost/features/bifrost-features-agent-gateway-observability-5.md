---
title: "Read Agent Logs: Inspect raw capture"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/observability.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Read Agent Logs: Inspect raw capture."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-4.md
---

# Read Agent Logs

> Source: https://docs.getbifrost.ai/features/agent-gateway/observability.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Read Agent Logs: Inspect raw capture.

## Inspect raw capture

Raw capture is disabled by default. Enable it in Agents → Agent Settings → Capture Raw Request and Response, then make a fresh request. The [configuration guide](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md) covers config.json and Helm deployment options.

Capture Raw Request and Response enabled in Agent Settings

Raw capture is separate from the structured conversation and event views. You can still read those views without storing raw HTTP payloads, subject to content-logging settings.

When capture exists, use the display and download actions to inspect the stored transport payload. A streaming HTTP response can contain SSE framing rather than one JSON document. gRPC raw capture is unavailable; use its structured details instead.

> [accordion] See a captured HTTP request and response
>
> We enabled raw capture before sending our research request, then opened its Raw Capture tab. The screenshot shows the stored request and response and their download links.
>
> Raw Capture with separate request and response downloads for a research task

Capture is limited to 1 MiB in each direction. Oversized or incomplete bodies are omitted. A missing capture therefore does not mean the agent returned an empty response. Local push-config GET and LIST operations do not have an upstream HTTP exchange to capture.

> [!NOTE]
>
> Raw transport bytes can include sensitive content and are not guaranteed to be secret-redacted. Parsed history redacts credential fields. Enable raw capture only where your logging policy permits it.

## Understand timing

Duration is the operation's measured elapsed time. Upstream latency measures the agent-facing call. Overhead accounts for the remaining gateway work. Expand the overhead breakdown to see where that time went.

| Category | What it includes |
| - | - |
| Protocol library | A2A SDK request handling and protocol work. |
| Middleware | Authentication and request middleware. |
| Plugins | Governance, logging, and other enabled hooks. |
| Serialization | Parsing and encoding protocol payloads. |
| Processing | Gateway preparation and push configuration or delivery storage work. |
| Client delivery | Writing streamed output and waiting for a slow client. |

Protocol library time may account for a large share of a small operation's overhead. It is measured SDK handling time, not an LLM generation measurement. Push operations can have more processing time because they read or write durable configuration and delivery state. A local push-config lookup can therefore have overhead and no upstream latency.

Compare similar operations and transports. A long-lived stream and a single task lookup measure different work; their durations are not interchangeable benchmarks.

> [accordion] See an overhead breakdown
>
> We expanded More details on our research operation to inspect its measured gateway overhead. The breakdown separates protocol handling from the other processing categories.
>
> An agent operation's timing breakdown with Protocol library, Processing, and other categories

## Understand timing (cont. 1)

> [accordion] Why are correlated logs missing?
>
> Check that the agent sends both headers on its outgoing Bifrost requests:
>
> ```http theme={null}
> x-bf-session-id: <A2A context ID>
> x-bf-agent-correlation-id: <A2A task ID>
> ```
>
> Task-level tabs match the task correlation ID. Session-level tabs match the context ID. Check the chosen time window, allow asynchronous log ingestion to settle, and confirm your account can read the related LLM or MCP logs. Calls sent directly to a provider or MCP server do not appear as Bifrost calls.

Next, review [Gateway settings and transports](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md) for deployment options. If a request is failing, jump to [Troubleshooting](by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting.md).
