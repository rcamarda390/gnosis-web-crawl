---
title: "Configuration: Bridges"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Bridges."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-6.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Bridges.

## Bridges

| Variable | Effect |
| - | - |
| CLAUDE_MEMORY_BRIDGE=true | Mirror compressed memories into Claude Code's memory file |
| CLAUDE_PROJECT_PATH | Required when the bridge is on; selects which project's memory file to sync |
| CLAUDE_MEMORY_LINE_BUDGET | Lines of memory the bridge file may hold (200) |
| OBSIDIAN_AUTO_EXPORT=true | Auto-export memories to an Obsidian vault on every consolidation |
