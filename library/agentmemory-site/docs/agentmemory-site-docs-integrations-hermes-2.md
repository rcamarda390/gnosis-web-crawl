---
title: "Hermes Agent: Lifecycle and limits"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/hermes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Hermes Agent: Lifecycle and limits."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md
---

# Hermes Agent

> Source: https://www.agent-memory.dev/docs/integrations/hermes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Hermes Agent: Lifecycle and limits.

## Lifecycle and limits

The provider supplies scoped recall before model calls, captures conversation turns, finalizes switched or ended sessions, provides context before compaction, and mirrors native memory writes. It also exposes memory\_recall, memory\_save, and memory\_search directly.
Capture retains up to 500 user characters and 2,000 assistant characters per turn. It does not capture individual tool executions. Automatic recall excludes project-wide lessons because they do not carry the provider's author scope. Shutdown waits are bounded, there is no durable offline queue, and notifications without stable event IDs are not deduplicated by the provider.
A native replacement evolves an earlier record only when its exact identity is known. Removing a Hermes entry does not delete AgentMemory records; use explicit deletion with verified record IDs.

## Optional MCP tools and skills

```bash theme={"dark"}
agentmemory connect hermes --with-mcp
```
This adds the installed package's stdio bridge under mcp\_servers.agentmemory. URL and credential values come from Hermes. The bridge requires the configured backend and does not silently create a standalone store. Existing MCP entries are preserved; review custom settings and use --with-mcp --force to refresh an absolute runtime path after moving the package.
MCP exposes the wider backend toolset without enforcing the native provider's profile or author filters. Enable it only for a trusted, deliberately shared backend, or use a separate AgentMemory instance and credential per isolated user. Skills requiring more than native save, recall, and search need this connection. Check discovery with Hermes's skills\_list and skill\_view.
For detailed profile and lifecycle contracts, see the [provider guide](https://github.com/rohitg00/agentmemory/tree/main/integrations/hermes).
