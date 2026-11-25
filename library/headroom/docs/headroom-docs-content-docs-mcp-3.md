---
title: "MCP Tools: Troubleshooting"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/mcp.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use MCP Tools: Troubleshooting."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-mcp.md
  - by-subject/headroom/docs/headroom-docs-content-docs-mcp-2.md
---

# MCP Tools

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/mcp.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use MCP Tools: Troubleshooting.

## Troubleshooting

"MCP SDK not installed" -- Run pip install "headroom-ai[mcp]".

"Proxy not running" -- Start the proxy with headroom proxy in another terminal. Only needed for proxy-backed retrieval.

"Entry not found or expired" -- Local content expires after 1 hour, proxy content after 30 minutes (configurable via HEADROOM_CCR_TTL_SECONDS).

Claude doesn't see headroom tools -- Run headroom mcp status, restart Claude Code, and verify with /mcp inside Claude Code.

### Claude Code /usage attributes a large share to headroom MCP

Claude Code counts MCP tool calls and MCP tool results as session context. If a
long-running workflow or a subagent-heavy command calls headroom_compress,
headroom_retrieve, or headroom_stats many times, /usage can show a visible
share under the headroom MCP server even when Headroom is saving tokens inside
individual tool results.

That number is not a direct "Headroom overhead" bill. It means Claude Code kept
Headroom MCP interactions in the conversation context. Deep research workflows
can amplify this because each subagent has its own requests and may keep its own
MCP results in context.

Use these checks when the MCP share looks high:

- Run headroom_stats and compare tokens_saved with the number of MCP calls.
- Use /compact after large MCP-backed investigation steps so old MCP tool
  results stop occupying the active context window.
- Prefer the proxy path for automatic compression of normal Claude Code traffic:
  headroom proxy plus ANTHROPIC_BASE_URL=http://127.0.0.1:8787 claude.
- Disable the MCP server for sessions where you only want proxy-level
  compression and do not need on-demand headroom_compress or
  headroom_retrieve.
- For deep research or custom subagent workflows, reduce unnecessary subagent
  fan-out first; subagent traffic usually dominates the usage picture before
  MCP overhead does.
