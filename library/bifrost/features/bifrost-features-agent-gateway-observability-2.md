---
title: "Read Agent Logs: Open an operation"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/observability.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Read Agent Logs: Open an operation."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-3.md
---

# Read Agent Logs

> Source: https://docs.getbifrost.ai/features/agent-gateway/observability.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Read Agent Logs: Open an operation.

## Open an operation

The detail view shows the operation, gateway status, agent, transports, available IDs, task state, and timing. The available tabs depend on the operation and data it produced.

We opened our research agent's SendMessage operation. The summary shows its status, IDs, transports, and latency; Conversation shows the request, completed task, and returned artifact.

A SendMessage operation with its summary and Conversation tab visible

| View | What to look for |
| - | - |
| Conversation | The message, returned task, status text, and artifacts. |
| Payload | Typed request or response details for non-conversation operations. |
| Events | Status and artifact updates associated with a stream or operation. |
| LLM Logs | Calls carrying this task ID as their agent correlation ID. |
| MCP Logs | Tool calls carrying this task ID as their agent correlation ID. |
| Raw Capture | Stored HTTP request and response bytes, when capture was enabled. |

An ID may be absent because the operation never had it. A card fetch has no task; an authentication failure may happen before the agent creates a context.

Agent operation timing measures the agent-facing work. Tokens and model cost belong to the correlated LLM logs; they are not separate token charges on the A2A operation itself.

## Inspect streaming work

Open a SendStreamingMessage or SubscribeToTask operation, then its Events tab. Events preserve their order and expose the available task, context, message, and artifact IDs.

Read task-state updates to follow progress. Read artifact updates to see output as it arrives. The final task state tells you whether work completed, failed, or needs input. A stream ending does not by itself mean the task completed.

We opened our travel agent's SendStreamingMessage operation and selected Events. Its five updates show the initial task, progress, artifact output, and completion in order. The first Artifact updated event is expanded to show the itinerary text emitted during the stream.

A travel task's five ordered streaming events, including status and artifact updates

## Inspect files and metadata

In the conversation or event view, inspect the artifact name, description, and parts. A file part can contain inline bytes or an external URI. Supported files may have a preview or download action; the payload shows the filename, MIME type, URI, and metadata when you need the exact representation.

Our travel agent returned a Lisbon itinerary artifact with a description and a text/plain file named lisbon-itinerary.txt. Its Download action saves the file.

A Lisbon itinerary file artifact showing its name, description, filename, MIME type, and Download action
