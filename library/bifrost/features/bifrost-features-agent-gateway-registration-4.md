---
title: "Register your first agent: A2A extensions"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/registration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Register your first agent: A2A extensions."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration-3.md
---

# Register your first agent

> Source: https://docs.getbifrost.ai/features/agent-gateway/registration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Register your first agent: A2A extensions.

## A2A extensions

Bifrost reads extension declarations from the upstream agent card and advertises those it can safely relay. Your client must still request extensions through A2A negotiation. Required extensions must be requested before an operation can proceed; requests for undeclared extensions are rejected before reaching the agent.

The card may declare at most 32 extensions, with absolute URIs no longer than 2048 bytes. Negotiated extension payloads are limited to 64 KiB. Invalid required declarations fail discovery; optional declarations that cannot be safely relayed are omitted.

Next, review [Authentication](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) for card fetching, agent credentials, and caller forwarding. Then configure [Agent access](by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md) for your callers.
