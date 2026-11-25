---
title: "Troubleshooting the GitLab MCP server: Debugging and development tools"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab MCP server: Debugging and development tools."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting-3.md
---

# Troubleshooting the GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab MCP server: Debugging and development tools.

## Debugging and development tools

[MCP Inspector](https://modelcontextprotocol.io/legacy/tools/inspector) is an interactive
developer tool for testing and debugging MCP servers. To run this tool, use the command
line and access the web interface to inspect the GitLab MCP Server.

```shell
npx -y @modelcontextprotocol/inspector npx
```
