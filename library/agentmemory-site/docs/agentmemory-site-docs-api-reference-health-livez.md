---
title: "Check liveness"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/health/livez.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Check liveness."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-health-livez-2.md
---

# Check liveness

> Source: https://www.agent-memory.dev/docs/api-reference/health/livez.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Check liveness.

> Public probe that reports whether the server process is up. It does not check storage or model providers.

This is the only route that needs no bearer secret. Use it for container and load balancer health checks. For storage, worker, and provider health, call [Get health](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-health-health.md) or run npx -y @agentmemory/agentmemory status.
