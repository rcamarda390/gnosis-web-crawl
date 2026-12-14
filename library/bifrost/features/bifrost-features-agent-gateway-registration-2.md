---
title: "Register your first agent: Authentication options"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/registration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Register your first agent: Authentication options."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration-3.md
---

# Register your first agent

> Source: https://docs.getbifrost.ai/features/agent-gateway/registration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Register your first agent: Authentication options.

## Authentication options

* Configure manually lets you override an inaccurate card or choose a different authentication setup. Use TLS and certificates for a private CA or mutual TLS.
* Forward Bifrost authentication passes the caller's credentials to agents that use Bifrost for LLM or MCP calls. Enable it and configure your agent to reuse those credentials on its model and tool requests to preserve caller attribution.

The [authentication guide](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) explains auto-selection, overrides, and what happens when two credentials use the same header.

Under Additional agent endpoints, select Allow for trusted addresses discovered in the card, or Add endpoint to enter another runtime origin. The card's own origin is permitted automatically. Include the scheme and port, such as https://research.internal:9000. Private destinations also need permission in Agent Settings → Private Network Allowlist.

Card-selected Authorization header authentication with TLS and credential forwarding controls

4. Grant access and create

Select the virtual keys allowed to call the agent. Leave Allow any virtual key off for a restricted agent, or turn it on to allow identified callers without an explicit agent grant.

Bifrost discovers supported A2A extensions from the agent card. No manual extension list is required. See A2A extensions for negotiation behavior.

Select Create, then reopen the registration to copy its gateway endpoints. Point your client at the Bifrost agent card, rather than the original server card, so discovery returns the gateway routes.

> [!NOTE]
>
> Agent grants restrict authenticated callers. Enable inference authentication enforcement for a deployment that must reject anonymous calls. See [access control](by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md).

## Check your registered agent

Your agent appears in Agent Catalog after registration. Reopen it to review its access and copy the gateway endpoints.

A registered research agent in the Agent Catalog with one virtual-key grant

Open the agent's action menu and select Edit. Under Gateway endpoints, use the copy button beside Agent card, JSON-RPC, REST, or gRPC. Give your client the gateway's agent card URL for discovery, or the endpoint for its chosen transport.

> [!NOTE]
>
> Each request to the gateway's agent card URL fetches the current card from your agent server, using the configured card-fetch authentication. Bifrost rewrites its endpoints and authentication requirements for gateway access before returning it. It does not return a cached registration-time card. If your server cannot provide the card, the request fails.

The edit form's Gateway endpoints section with copy buttons for the agent card and each transport
