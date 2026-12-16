---
title: "Hermes Agent: Optional MCP tools and skills"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/hermes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Hermes Agent: Optional MCP tools and skills."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md
---

# Hermes Agent

> Source: https://www.agent-memory.dev/docs/integrations/hermes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Hermes Agent: Optional MCP tools and skills.

## Optional MCP tools and skills

```bash theme={"dark"}
agentmemory connect hermes --with-mcp
```

This adds the installed package's stdio bridge under mcp_servers.agentmemory. URL and credential values come from Hermes. The bridge requires the configured backend and does not silently create a standalone store. Existing MCP entries are preserved; review custom settings and use --with-mcp --force to refresh an absolute runtime path after moving the package.

MCP exposes the wider backend toolset without enforcing the native provider's profile or author filters. Enable it only for a trusted, deliberately shared backend, or use a separate AgentMemory instance and credential per isolated user. Skills requiring more than native save, recall, and search need this connection. Check discovery with Hermes's skills_list and skill_view.

For detailed profile and lifecycle contracts, see the [provider guide](https://github.com/rohitg00/agentmemory/tree/main/integrations/hermes).
