---
title: "Memory types: Slots"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/memory-types.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Memory types: Slots."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md
---

# Memory types

> Source: https://www.agent-memory.dev/docs/memory-types.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Memory types: Slots.

## Slots

Small, size-limited text blocks with a label, such as persona, user\_preferences, tool\_guidelines, project\_context, and guidance. The agent reads and edits them with the memory\_slot\_\* tools, and they come first in the context that is injected at session start. Slots are off by default. Set AGENTMEMORY\_SLOTS=true to turn them on.
