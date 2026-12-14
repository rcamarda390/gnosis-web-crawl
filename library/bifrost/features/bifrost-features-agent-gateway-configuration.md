---
title: "Gateway settings and transports"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway settings and transports."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration-2.md
---

# Gateway settings and transports

> Source: https://docs.getbifrost.ai/features/agent-gateway/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway settings and transports.

> Configure public endpoints, JSON-RPC, REST, gRPC, raw capture, and declarative deployment.

Your client connects to Bifrost. Bifrost connects to the registered agent. Those two connections can use different A2A transports.

## Copy the client-facing endpoints

Open a registration in Agents → Agent Catalog and copy its Gateway endpoints.

| Transport | Endpoint for library-research |
| - | - |
| Agent card | https://bifrost.example.com/agents/a2a/library-research/.well-known/agent-card.json |
| JSON-RPC | https://bifrost.example.com/agents/a2a/library-research/json-rpc |
| HTTP+JSON, labeled REST | https://bifrost.example.com/agents/a2a/library-research/rest |
| gRPC, when enabled | library-research.a2a.example.com:443 |

An A2A client can discover the available interfaces from the gateway's served card. The upstream card determines the agent-facing interfaces. Bifrost can bridge any of these transports; your agent does not need to expose the same transport as your client.

The upstream card's eligible interface order determines the initial choice. See [transport selection and recovery](by-subject/bifrost/features/bifrost-features-agent-gateway-transports-and-recovery.md) for preference, failover, card refresh, and the cases where Bifrost deliberately does not replay a request.

The gateway accepts A2A v1. An explicitly incompatible A2A-Version is rejected. Let an A2A v1 SDK negotiate the wire format, or use the v1 method and field names in the [registration example](by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md).

## Set the public base URL

Set External Client URL to enable Agent Gateway protocol operations. Use Bifrost's public base URL, reachable by your clients and upstream agents. Bifrost uses it for endpoints advertised in served agent cards and for push-notification callback URLs, including behind a reverse proxy.

When this URL is unset or its reference resolves to an empty value, HTTP agent-card, JSON-RPC, REST, and push-callback endpoints return 503 Service Unavailable. A2A gRPC operations return UNAVAILABLE, even if the gRPC listener is configured. Agent registration, editing, and other management APIs remain available.

Agent Gateway settings with a public base URL, private network allowlist, and raw capture toggle

> [tab] Web UI
>
> Open Agents → Agent Settings, set External Client URL, and select Save Changes. Use a base URL such as https://bifrost.example.com, not an individual agent's route; include the server.base_path prefix if Bifrost is served under one (https://bifrost.example.com/bifrost).

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "a2a_external_client_url": "https://bifrost.example.com"
>   }
> }
> ```
>
> You can use env.BIFROST_EXTERNAL_URL instead of a literal URL. Include the server.base_path prefix if Bifrost is served under one (https://bifrost.example.com/bifrost).

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   client:
>     a2aExternalClientUrl: https://bifrost.example.com
> ```
>
> Include the server.base_path prefix if Bifrost is served under one (https://bifrost.example.com/bifrost).

Bifrost does not infer this URL from Host or forwarded request headers. Configure it explicitly.
