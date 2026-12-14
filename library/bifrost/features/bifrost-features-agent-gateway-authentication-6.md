---
title: "Authentication: When authentication fails"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/authentication.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Authentication: When authentication fails."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-5.md
---

# Authentication

> Source: https://docs.getbifrost.ai/features/agent-gateway/authentication.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Authentication: When authentication fails.

## When authentication fails

| Symptom | Check first |
| - | - |
| Card fetch fails | Card URL, card credentials, and the card connection's TLS settings. Runtime credentials do not authenticate this fetch. |
| Card loads but requests are unauthorized upstream | Request authentication, selected card requirement, and the same-header forwarding policy. |
| Registration reports a requirement mismatch | Refetch the card and choose a complete requirement, or deliberately configure authentication manually. |
| LLM or MCP logs show a service key | Confirm your server reuses the forwarded caller credential instead of its shared service key. |
| Bifrost refuses the caller | Check the client's Bifrost credential and [agent access](by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md). |

Next, configure [Agent access](by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md) to choose who can call the registered agent.
