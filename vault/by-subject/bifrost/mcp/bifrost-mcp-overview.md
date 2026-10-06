---
title: "Overview"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-mcp-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> Enable AI models to discover and execute external tools dynamically. Transform static chat models into action-capable agents.

## What is MCP?

**Model Context Protocol (MCP)** is an open standard that enables AI models to seamlessly discover and execute external tools at runtime. Instead of being limited to text generation, AI models can interact with filesystems, search the web, query databases, and execute custom business logic through external MCP servers.

Bifrost provides a comprehensive MCP integration that goes beyond simple tool execution:

* **MCP Client**: Connect to any MCP-compatible server (filesystem tools, web search, databases, etc.)
* **MCP Server**: Expose your connected tools to external MCP clients (like Claude Desktop)
* **Agent Mode**: Autonomous tool execution with configurable auto-approval
* **Code Mode**: Let AI write and execute Python to orchestrate multiple tools

## Security-First Design

<Note>
  By default, Bifrost does NOT automatically execute tool calls. All tool execution requires explicit API calls, ensuring human oversight for potentially dangerous operations. However, you can enable [Agent Mode](./agent-mode) to allow automatic execution of specific tools via the `tools_to_auto_execute` configuration.
</Note>

**Key Security Principles:**

| Principle | Description |
| - | - |
| **Explicit Execution** | Tool calls from LLMs are suggestions only - execution requires separate API call |
| **Granular Control** | Filter tools per-request, per-client, or per-virtual-key |
| **Opt-in Auto-execution** | Agent mode with auto-execution must be explicitly configured |
| **Stateless Design** | Each API call is independent - your app controls conversation state |

## Key Capabilities

<CardGroup cols={2}>
  <Card title="Connect to MCP Servers" icon="plug" href="./connecting-to-servers">
    Connect to external MCP servers via STDIO, HTTP, or SSE protocols with automatic retry logic
  </Card>

  <Card title="Authentication" icon="shield-check" href="./auth/overview">
    Pick the right auth type for each MCP — None, Headers, OAuth, Per-User OAuth, Per-User Headers, Token Exchange
  </Card>

  <Card title="MCP Sessions" icon="table" href="./sessions">
    Inspect, re-authenticate, edit values, and revoke per-user MCP credentials
  </Card>

  <Card title="Tool Execution" icon="play" href="./tool-execution">
    Execute tools with full control over approval and conversation flow
  </Card>

  <Card title="Agent Mode" icon="robot" href="./agent-mode">
    Enable autonomous tool execution with configurable auto-approval
  </Card>

  <Card title="Code Mode" icon="code" href="./code-mode">
    Let AI write Python to orchestrate multiple tools in one request
  </Card>

  <Card title="Connection Resilience" icon="shield-check" href="./connecting-to-servers#connection-resilience-and-retry-logic">
    Automatic exponential backoff retry logic handles transient failures gracefully
  </Card>

  <Card title="MCP Gateway Mode" icon="server" href="#bifrost-as-an-mcp-gateway">
    Expose Bifrost as an MCP server for Claude Desktop and other clients
  </Card>

  <Card title="Tool Hosting" icon="toolbox" href="./tool-hosting">
    Register custom tools directly in your Go application
  </Card>

  <Card title="Tool Filtering" icon="filter" href="./filtering">
    Control which tools are available per request or per virtual key
  </Card>
</CardGroup>
