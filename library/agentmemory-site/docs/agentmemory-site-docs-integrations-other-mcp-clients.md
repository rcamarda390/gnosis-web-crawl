---
title: "Other MCP clients"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/other-mcp-clients.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Other MCP clients."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients-2.md
---

# Other MCP clients

> Source: https://www.agent-memory.dev/docs/integrations/other-mcp-clients.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Other MCP clients.

> Claude Desktop, Roo Code, Kilo Code, Goose, Aider, DeepSeek Harness, OpenHuman, and any other MCP host

Cline, Continue, Hermes, Pi, Oh My Pi, Warp, Zed, Kiro, and Qwen Code each have their own setup page now:

> [card] [Cline](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cline.md)
>
> MCP wiring through ~/.cline/mcp.json, plus a project rule file.

> [card] [Continue](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue.md)
>
> MCP wiring through config.yaml or legacy config.json.

> [card] [Hermes Agent](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md)
>
> Native memory provider, scoped credentials, skills, and optional MCP.

> [card] [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md)
>
> Native recall, capture, skills, and optional MCP.

> [card] [pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md)
>
> Native recall and capture, bundled skills, and optional MCP.

> [card] [Warp](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-warp.md)
>
> MCP wiring through .mcp.json, plus auto-discovered skills.

> [card] [Zed](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-zed.md)
>
> MCP wiring under context_servers, Zed's own key.

> [card] [Kiro](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kiro.md)
>
> MCP wiring through settings/mcp.json, plus a steering file.

> [card] [Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md)
>
> MCP wiring plus Claude-Code-compatible hooks.

This page covers the rest: the clients with no dedicated page, starting the server with npx @agentmemory/agentmemory, wiring the client, restarting it, then verifying with one prompt and the viewer at http://localhost:3113 or the [authenticated recall example](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md).

## DeepSeek Harness

Start AgentMemory, then enable MCP and the bundled native capture plugin:

```bash theme={"dark"}
npm install -g @agentmemory/agentmemory
agentmemory connect dsh --with-hooks
```

Restart Harness after setup. The connector updates $DSH_HOME/cordis.patch.yml (~/.dsh by default), preserving other plugins and operation placement. It adds the @deepseek-ai/dsh-mcp-client MCP entry and a native plugin path to dist/integrations/dsh.mjs in the installed AgentMemory package. No separate DSH plugin package is needed. Omit --with-hooks for MCP only.

The native plugin captures prompts, assistant replies, tool results and failures, permission prompts, and compaction summaries. It opens and closes memory sessions and supplies saved context as reference data before the first model request. Images and synthetic user messages are excluded. Shared [capture filters and the bounded offline spool](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) apply.

Setup also adds memory guidance to $DSH_HOME/AGENTS.md; --no-guidelines skips it. MCP tools appear as mcp__agentmemory__<tool>. Set AGENTMEMORY_URL and any explicit AGENTMEMORY_SECRET in the environment that launches Harness; the patch evaluates them at startup using Harness's !!js syntax. Credentials are not copied into the patch. Loopback connections discover local credentials; remote endpoints need HTTPS and an explicit matching token.

After upgrading or moving AgentMemory, reconnect with --with-hooks to refresh the plugin path. If the old Claude Code bridge is detected, run agentmemory connect dsh --with-hooks --force to replace it and refresh the MCP entry. Existing hook manifest files are preserved.

Ask the agent to save a distinctive fact and recall it in a new session. With hooks enabled, also confirm the session and prompt appear in the viewer; successful MCP calls alone do not verify automatic capture.
