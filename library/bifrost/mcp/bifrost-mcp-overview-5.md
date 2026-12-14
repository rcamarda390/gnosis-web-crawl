---
title: "Overview: Per-Virtual Key Tool Access"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Per-Virtual Key Tool Access."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-6.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Per-Virtual Key Tool Access.

## Per-Virtual Key Tool Access

Configure which tools each Virtual Key can access:

```json theme={null}
{
  "governance": {
    "virtual_keys": [
      {
        "name": "production-key",
        "mcp_configs": [
          {
            "mcp_client_name": "filesystem",
            "tools_to_execute": ["read_file", "list_directory"]
          },
          {
            "mcp_client_name": "web_search",
            "tools_to_execute": ["*"]
          }
        ]
      },
      {
        "name": "admin-key",
        "mcp_configs": [
          {
            "mcp_client_name": "filesystem",
            "tools_to_execute": ["*"]
          },
          {
            "mcp_client_name": "database",
            "tools_to_execute": ["*"]
          }
        ]
      }
    ]
  }
}
```

A client marked Allow by Default (allow_by_default in its configuration) is available, with all of its tools, to every key that does not configure it explicitly. A key's own configuration for that client takes precedence, including an empty tool list, which blocks it for that key.

Learn more about Virtual Key tool filtering in [MCP Tool Filtering](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md).

## Tool Auto-Execution Is Client-Side in Gateway Mode

The tools_to_auto_execute field on an MCP client config controls whether Bifrost auto-runs a tool call vs. surfacing it for manual approval. This setting only applies in [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) — when Bifrost is also running the LLM loop and gating tool calls between model turns.

When you use Bifrost purely as an MCP Gateway (the setup this page covers — Claude Desktop, Cursor, Cline, or any other MCP host connecting to Bifrost over /mcp), Bifrost has no LLM loop and no concept of "auto-execute vs. wait for approval." Bifrost just exposes tools over the MCP protocol; the host application is the one running the agent loop, deciding whether each tools/call requires user confirmation, and surfacing the approval UI.

Configure the auto-approval policy in your MCP client's own settings:

* Claude Desktop: tool-approval is per-tool in the host's settings.
* Cursor / Cline / Continue: each has its own "auto-approve" or "trust" lists in the MCP integration config.
* Custom MCP hosts: the SDK you're using (mark3labs/mcp-go, @modelcontextprotocol/sdk-typescript, etc.) typically exposes a callback for tool-call confirmation that you wire up yourself.

tools_to_auto_execute set on the Bifrost MCP client config will be silently ignored in gateway mode — it isn't an error, just a no-op.

## Advanced Gateway Features
