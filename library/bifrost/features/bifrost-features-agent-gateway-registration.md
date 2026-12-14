---
title: "Register your first agent"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/registration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Register your first agent."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration-2.md
---

# Register your first agent

> Source: https://docs.getbifrost.ai/features/agent-gateway/registration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Register your first agent.

> Connect an existing A2A agent to Bifrost using the dashboard, config.json, or Helm.

You need a running A2A agent and its agent card URL. Bifrost must be able to reach both the card and the endpoints advertised in it.

For private-network agents, first add the required destinations in [Agent Settings → Private Network Allowlist](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md). If the card and runtime use different origins, configure [Additional agent endpoints](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) in the registration too.

Before calling agents through Bifrost, set Agents → Agent Settings → External Client URL as described in [Gateway settings and transports](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md). You can register and manage agents while this setting is empty, but their gateway protocol endpoints remain disabled.

We used our library-research agent, which answers questions about software libraries, for these screenshots. Follow the steps with your own A2A agent and replace the example name, domain, and credentials with yours.

## Register in the dashboard

1. Open the Agent Catalog

Open Agents → Agent Catalog and select New Agent.

Give the registration a name such as library-research. Use lowercase letters, digits, and single hyphens. The name becomes part of the gateway URL.

> [!NOTE]
>
> For gRPC, agent names must be 63 characters or fewer because the name becomes a DNS label, such as library-research in library-research.a2a.example.com. Longer names can still use JSON-RPC and REST.

2. Fetch the agent card

Enter the complete agent card URL, including the path to the card, for example https://research.example.com/.well-known/agent-card.json. The base URL alone, such as https://research.example.com, is not enough. Select Fetch.

> [accordion] Fetching a private agent card
>
> Before selecting Fetch, expand Card fetch options and enter the credentials required to read the card. Bifrost uses these credentials for card discovery. Configure credentials for sending work separately under Request authentication.

The preview shows the agent's skills, interfaces, capabilities, and advertised authentication. Check that this is the agent you intended to register.

New agent registration with separate card fetch and request authentication controls

3. Check request authentication

The card's requirements select the request authentication fields. Fill in the credentials your agent expects.
