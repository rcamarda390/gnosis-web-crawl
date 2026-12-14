---
title: "Overview: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Troubleshooting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-10.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Troubleshooting.

## Troubleshooting

> [accordion] No tools showing up
>
> 1. Verify MCP clients are connected in Bifrost
> 2. Check that tools_to_execute includes the expected tools
> 3. If using Virtual Keys, verify the VK has MCP tool access configured

> [accordion] Virtual Key authentication failing
>
> 1. Ensure the Virtual Key exists and is active
> 2. Check the header format (Bearer prefix for Authorization)
> 3. Verify enforce_auth_on_inference setting matches your setup

## Next Steps

1. Connect to MCP Servers

[Set up your first MCP client connection →](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md)

2. Choose Authentication (if needed)

[Pick the right auth type for your MCP servers →](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md)

3. Enable Code Mode (for 3+ servers)

[Learn how Code Mode reduces costs by up to 92.2% →](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)

4. Execute Tools

[Learn the tool execution workflow →](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md)

5. Enable Agent Mode

[Configure autonomous tool execution →](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
