---
title: "End a session"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/sessions/end.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use End a session."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-sessions-end-2.md
---

# End a session

> Source: https://www.agent-memory.dev/docs/api-reference/sessions/end.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use End a session.

> Mark a session as finished. Send final false from per-turn hooks to wait until the session is idle.

An unknown, malformed, or already completed session returns 200 with ended: false and writes nothing.
