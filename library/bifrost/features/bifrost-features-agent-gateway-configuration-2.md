---
title: "Gateway settings and transports: Push callback routing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway settings and transports: Push callback routing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration-3.md
---

# Gateway settings and transports

> Source: https://docs.getbifrost.ai/features/agent-gateway/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway settings and transports: Push callback routing.

## Push callback routing

When you register a callback through Bifrost, the agent sends updates to Bifrost, which delivers them to your application's callback.

```mermaid theme={null}
sequenceDiagram
    participant App as Your application
    participant BF as Bifrost
    participant Agent as A2A agent
    App->>BF: Register task callback and authentication
    BF->>Agent: Register Bifrost callback and separate token
    Agent->>BF: Push notification with task update
    BF->>App: Deliver update to original callback
    App-->>BF: HTTP 2xx acknowledges delivery
```

Bifrost constructs the agent's callback URL as <base-url>/agents/a2a/<agent-name>/push/callback. Allow the upstream agent to reach this route through your proxy or ingress.

For example, a research agent can notify your application's /callbacks/research endpoint when a report is ready. The agent receives Bifrost's callback URL, and Bifrost forwards the updates to /callbacks/research. This keeps push notifications and delivery attempts observable through the gateway.

Once the gateway is configured, follow [Push notifications](by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md) to register your application's callback.

## Permit private agent destinations

Bifrost checks the destination address before opening a connection for agent card discovery, OAuth discovery and token requests, and runtime HTTP or gRPC calls. Public destinations are allowed. To connect to an internal agent or authorization server, add its hostname, IP address, or CIDR range to Private Network Allowlist in Agents → Agent Settings.

```mermaid theme={null}
%%{init: {"flowchart": {"rankSpacing": 20, "nodeSpacing": 30}, "themeVariables": {"fontSize": "14px"}}}%%
flowchart TD
    URL["Card, OAuth, or runtime URL"] --> DNS["Resolve destination"]
    DNS --> Check{"Public or allowlisted?"}
    Check -->|Yes| Connect["Connect to checked address"]
    Check -->|No| Block["Block connection"]
```

For example, allow research.internal to connect to an agent on your private network. Entries have no scheme, port, or path. Use 10.20.0.0/16 only when Bifrost needs to reach that entire network. Link-local and cloud metadata addresses remain blocked even if an entry matches them.

> [tab] Web UI
>
> Sign in with dashboard authentication, open Agents → Agent Settings, add the destinations to Private Network Allowlist, and select Save Changes. Private permissions require dashboard authentication. Operations performed with authentication bypassed cannot use them.
