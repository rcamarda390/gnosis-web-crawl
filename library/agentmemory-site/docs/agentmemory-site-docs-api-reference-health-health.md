---
title: "Get health"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/health/health.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Get health."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-health-health-2.md
---

# Get health

> Source: https://www.agent-memory.dev/docs/api-reference/health/health.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Get health.

> Authenticated health status with function metrics. Returns 503 when the status is critical.

Unlike [Check liveness](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-health-livez.md), this route needs the bearer secret. See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md) for the same information with suggested fixes.
