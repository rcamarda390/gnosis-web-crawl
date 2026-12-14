---
title: "Transport selection and recovery"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/transports-and-recovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Transport selection and recovery."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-transports-and-recovery-2.md
---

# Transport selection and recovery

> Source: https://docs.getbifrost.ai/features/agent-gateway/transports-and-recovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Transport selection and recovery.

> Understand which agent interface Bifrost chooses, when it tries another endpoint, and how to recover interrupted work.

Your client chooses how to reach Bifrost. Bifrost independently chooses an interface advertised by your agent's card. A REST client can therefore reach an agent that only exposes JSON-RPC, or a JSON-RPC client can reach a gRPC agent.

## How Bifrost chooses the upstream

Bifrost reads the card's supportedInterfaces and keeps interfaces with a supported A2A v1 version, binding, and valid endpoint. It supports JSONRPC, HTTP+JSON, and GRPC.

Eligible interfaces are ordered by protocol version, highest first. Equal versions preserve their order in the card. Currently, eligible interfaces use the supported v1 version, so card order determines the initial preference. There is no fixed rule that prefers gRPC over HTTP or matches the caller's transport.

To choose the initial transport, update the agent card served by your A2A server. Put the preferred interface first in its supportedInterfaces list. For example, this card advertises JSON-RPC as the first choice and gRPC as an alternative:

```json theme={null}
{
  "supportedInterfaces": [
    {
      "url": "https://research.example.com/json-rpc",
      "protocolBinding": "JSONRPC",
      "protocolVersion": "1.0"
    },
    {
      "url": "research.example.com:443",
      "protocolBinding": "GRPC",
      "protocolVersion": "1.0"
    }
  ]
}
```

The example shows only the supportedInterfaces part of the card.

In Bifrost → Agent Gateway, register the URL where that server serves its agent card and configure authentication if needed. Bifrost fetches the card and discovers the available transports from it.

> [!NOTE]
>
> Switching transports changes how Bifrost reaches the agent. For example, if JSON-RPC creates a task and a later GetTask call uses gRPC, the gRPC endpoint needs access to that same task. Bifrost does not copy task state between endpoints, so interfaces advertised on one card should use a shared task store or the same agent process.

## What happens when an interface fails?

Bifrost keeps the currently selected interface for subsequent operations. An endpoint failure can move future requests to the next eligible interface. After the final candidate, selection wraps so an earlier endpoint can recover.

For a unary operation, Bifrost retries the current operation only for failures that indicate the endpoint was not reached or cannot serve that operation. Each candidate gets at most one attempt for that operation.

| Failure | Current unary operation | Later operations |
| - | - | - |
| Dial failure before delivery | Try the next candidate, if available. | Start with the advanced candidate. |
| HTTP 404, 405, 410, or 426 | Try the next candidate. | Advance and refresh the cached card in the background. |
| A2A method not found or gRPC Unimplemented | Try the next candidate. | Advance to another interface. |
| HTTP 5xx, broken response, or ambiguous network failure | Return the error without replaying the operation. | May advance to another interface. |
| Caller cancellation or deadline | Return the error. | Keep the current preference. |
| Authentication, validation, or other protocol error | Return the error. | Do not treat it as transport failover. |

An ambiguous failure may happen after the agent started work. Replaying it could create a second task. Retrieve the known task first, or use your application's retry and deduplication policy if no task ID was returned.

> [accordion] Example: the first endpoint starts work, then returns an error
>
> The card advertises JSON-RPC first and REST second. JSON-RPC receives your message, but its connection closes before Bifrost receives the result.
>
> Bifrost returns that error and moves later traffic toward REST. It does not send the same message again automatically. Your application still needs to determine whether the original task exists before submitting more work.
>
> An explicit endpoint failure, such as a refused connection, can instead try REST within the original unary operation.
