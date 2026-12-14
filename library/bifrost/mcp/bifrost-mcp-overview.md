---
title: "Overview"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview.

> Enable AI models to discover and execute external tools dynamically. Transform static chat models into action-capable agents.

## What is MCP?

Model Context Protocol (MCP) is an open standard that enables AI models to seamlessly discover and execute external tools at runtime. Instead of being limited to text generation, AI models can interact with filesystems, search the web, query databases, and execute custom business logic through external MCP servers.

Bifrost provides a comprehensive MCP integration that goes beyond simple tool execution:

* MCP Client: Connect to any MCP-compatible server (filesystem tools, web search, databases, etc.)
* MCP Server: Expose your connected tools to external MCP clients (like Claude Desktop)
* Agent Mode: Autonomous tool execution with configurable auto-approval
* Code Mode: Let AI write and execute Python to orchestrate multiple tools

## Security-First Design

> [!NOTE]
>
> By default, Bifrost does NOT automatically execute tool calls. All tool execution requires explicit API calls, ensuring human oversight for potentially dangerous operations. However, you can enable [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) to allow automatic execution of specific tools via the tools_to_auto_execute configuration.

Key Security Principles:

| Principle | Description |
| - | - |
| Explicit Execution | Tool calls from LLMs are suggestions only - execution requires separate API call |
| Granular Control | Filter tools per-request, per-client, or per-virtual-key |
| Opt-in Auto-execution | Agent mode with auto-execution must be explicitly configured |
| Stateless Design | Each API call is independent - your app controls conversation state |

## Key Capabilities

> [card] [Connect to MCP Servers](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md)
>
> Connect to external MCP servers via STDIO, HTTP, or SSE protocols with automatic retry logic

> [card] [Authentication](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md)
>
> Pick the right auth type for each MCP — None, Headers, OAuth, Per-User OAuth, Per-User Headers, Token Exchange

> [card] [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md)
>
> Inspect, re-authenticate, edit values, and revoke per-user MCP credentials

> [card] [Tool Execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md)
>
> Execute tools with full control over approval and conversation flow

> [card] [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
>
> Enable autonomous tool execution with configurable auto-approval

> [card] [Code Mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)
>
> Let AI write Python to orchestrate multiple tools in one request

> [card] [Connection Resilience](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md)
>
> Automatic exponential backoff retry logic handles transient failures gracefully

> [card] MCP Gateway Mode
>
> Expose Bifrost as an MCP server for Claude Desktop and other clients

> [card] [Tool Hosting](by-subject/bifrost/mcp/bifrost-mcp-tool-hosting.md)
>
> Register custom tools directly in your Go application

> [card] [Tool Filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md)
>
> Control which tools are available per request or per virtual key
