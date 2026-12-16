---
title: "Record an observation"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/sessions/observe.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Record an observation."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-sessions-observe-2.md
---

# Record an observation

> Source: https://www.agent-memory.dev/docs/api-reference/sessions/observe.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Record an observation.

> Capture one hook event, such as a prompt or tool call, as an observation in a session.
This is the route that capture hooks post to. Each observation is stored as a searchable record. With an active LLM provider and AGENTMEMORY\_AUTO\_COMPRESS=true, it is also enriched by the model after capture. See [Memory types](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md) and [MCP only or hooks](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-capture-modes.md).
