---
title: "Transport selection and recovery: Streaming recovery"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/transports-and-recovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Transport selection and recovery: Streaming recovery."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-transports-and-recovery.md
---

# Transport selection and recovery

> Source: https://docs.getbifrost.ai/features/agent-gateway/transports-and-recovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Transport selection and recovery: Streaming recovery.

## Streaming recovery

Bifrost does not automatically replay a streaming operation, even if it fails before the first event. Replaying a stream can duplicate work or output.

An interface failure can change the choice for later requests. If you received a task ID, use GetTask to inspect it and SubscribeToTask to observe further updates. Subscription follows the capabilities and behavior of your agent; Bifrost does not promise to replay every event missed during a disconnect.

Disconnecting the client stops the upstream stream connection. It does not cancel the agent's task. Use CancelTask when you intend to stop the work.

## When the agent card changes

Each client request to the gateway's agent card URL fetches the current card from your agent server. Bifrost rewrites its interfaces to gateway endpoints and exposes the authentication callers use with Bifrost. It does not serve a cached card if that fetch fails; the client receives an error.

Agent request clients can reuse previously discovered interfaces. Endpoint statuses suggesting a stale address trigger a background card refresh. That refresh is throttled; it does not guarantee the current failed operation succeeds. If the card cannot be refreshed, investigate discovery authentication and reachability.

> [accordion] Why are the original card signatures absent?
>
> Bifrost changes endpoints and authentication requirements in the card it serves. Those changes invalidate signatures over the upstream document, so Bifrost removes the original signatures from its rewritten card. The registration preview can still show the upstream signatures; raw HTTP capture can preserve the original document when enabled.

> [accordion] Which endpoints are eligible?
>
> HTTP interfaces require absolute HTTP or HTTPS URLs without embedded credentials. gRPC interfaces require an explicit host and port with no path, query, or embedded credentials. A bare gRPC host:port and https://host:port use TLS; http://host:port explicitly requests plaintext.
>
> An HTTPS card cannot downgrade agent traffic to plaintext, except for loopback development endpoints. Unsupported bindings, incompatible protocol versions, and invalid endpoints do not become fallback candidates. Registration requires at least one eligible interface.

## When the agent card changes (cont. 1)

> [accordion] Does updating or disabling an agent affect a running stream?
>
> Changing a registration can replace its runtime and end in-flight streams. Disabling or deleting the registration stops new traffic and can terminate its active connections. The upstream agent still owns task state. Retrieve the task after the agent becomes reachable again rather than assuming the gateway connection's end canceled the work.

Open [Agent Logs](by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md) to compare the recorded downstream and upstream transports. Upstream latency can include multiple candidate attempts within one unary operation. For deployment settings, see [gateway settings](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md).

For callback-based updates, continue with [Push notifications](by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md).
