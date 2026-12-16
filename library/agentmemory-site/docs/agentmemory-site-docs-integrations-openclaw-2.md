---
title: "OpenClaw: Optional full MCP tools"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/openclaw.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use OpenClaw: Optional full MCP tools."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md
---

# OpenClaw

> Source: https://www.agent-memory.dev/docs/integrations/openclaw.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenClaw: Optional full MCP tools.

## Optional full MCP tools

```bash theme={"dark"}
agentmemory connect openclaw --with-mcp
```

This adds mcp.servers.agentmemory, pointing to the installed package's dist/standalone.mjs in forced proxy mode. It migrates the connector's recognized older mcpServers.agentmemory entry; unrelated legacy entries need separate migration. Existing custom MCP settings are preserved unless --force is supplied. Keep the package installation available and reconnect after moving it.

MCP exposes the full backend tool surface without the native plugin's automatic profile filters. Use it for a deliberately shared, trusted backend. Skills that call memory tools require this connection; native recall and capture do not. Existing MCP connections are not removed by native-only setup.

See the [plugin guide](https://github.com/rohitg00/agentmemory/tree/main/integrations/openclaw) for packaging and verification details.
