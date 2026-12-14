---
title: "Agent access: Diagnose an access failure"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/access-control.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent access: Diagnose an access failure."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control-3.md
---

# Agent access

> Source: https://docs.getbifrost.ai/features/agent-gateway/access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent access: Diagnose an access failure.

## Diagnose an access failure

Check these in order:

1. Is the agent enabled and is the registration name correct?
2. Is the client sending a valid, active credential? An explicitly invalid key is refused even if another user identity is available. A signed-in user with no key is still checked against the user's own grants.
3. Does the key or its governing profile grant the agent, or does the agent allow default access?
4. If a project header is present, is the caller admitted to that project and does its access rule allow the agent? An unadmitted project currently falls back to caller access, as described above.
5. If only an LLM or MCP call fails, inspect that call's provider or tool permissions and the credential your server used.

Use [Agent Logs](by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md) to inspect the failed operation. Check the reported error before changing permissions; an upstream authentication failure needs a different fix from a gateway access denial.

For JSON-RPC clients, inspect the response's error field as well as its HTTP status. A denied agent operation returns a protocol error such as -31403, with a message identifying the agent or project that refused access. A successful HTTP exchange alone does not prove the operation succeeded.

Next, read [Messages, tasks, and events](by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks.md) to send work to your registered agent and follow its progress.
