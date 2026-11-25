---
title: "MCP Tools: MCP host configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/mcp.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use MCP Tools: MCP host configuration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-mcp.md
  - by-subject/headroom/docs/headroom-docs-content-docs-mcp-3.md
---

# MCP Tools

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/mcp.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use MCP Tools: MCP host configuration.

## MCP host configuration

For MCP hosts that let you configure a local stdio server, point them at headroom mcp serve. If you also run the proxy, pass the proxy URL explicitly so retrieval and stats come from the intended proxy instance.

If you are publishing or consuming Headroom through an MCP registry, use the canonical descriptor at https://github.com/headroomlabs-ai/headroom/blob/main/server.json. It captures the package form for headroom-ai[mcp] and the current headroom mcp serve launch contract in one file.

```json
{
  "mcpServers": {
    "headroom": {
      "type": "stdio",
      "command": "headroom",
      "args": ["mcp", "serve", "--proxy-url", "http://127.0.0.1:8787"]
    }
  }
}
```

For multiple proxy instances, register one stdio MCP server per proxy URL:

```json
{
  "mcpServers": {
    "headroom": {
      "type": "stdio",
      "command": "headroom",
      "args": ["mcp", "serve", "--proxy-url", "http://127.0.0.1:8787"]
    },
    "headroom-azure": {
      "type": "stdio",
      "command": "headroom",
      "args": ["mcp", "serve", "--proxy-url", "http://127.0.0.1:8788"]
    }
  }
}
```

If you need Streamable HTTP instead of stdio, run headroom mcp serve --transport http and point your MCP host at that endpoint. The default path is /mcp, and the default port is 8788.

The HTTP transport only answers requests whose Host header names the address it is bound to (127.0.0.1, localhost or [::1] with the bound port for a loopback or 0.0.0.0 bind), and refuses browser requests from any other origin. If clients reach it through another name, such as a hostname or a reverse proxy, list them in HEADROOM_MCP_ALLOWED_HOSTS (comma-separated) exactly as clients send them in Host: name:port, or just name when the port is the scheme default (80 or 443, e.g. behind a TLS reverse proxy).

Do not assume that a running proxy exposes an HTTP MCP endpoint at /mcp. The proxy serves its own API; it does not automatically provide the MCP HTTP transport.

## command: "headroom" fails to start

The configurations above use "command": "headroom", which only works if the headroom
executable is on the PATH your MCP host (Codex, etc.) sees at startup. If you installed Headroom
into a project virtualenv — for example with uv add headroom-ai — the CLI lives only inside
that venv, and the host fails at launch with:

```text
MCP client for `headroom` failed to start: MCP startup failed: No such file or directory (os error 2)
```

Install Headroom so it's globally on PATH — uv tool install "headroom-ai[mcp]" (or
pipx install "headroom-ai[mcp]") — or replace "headroom" with the absolute path to the binary
(command -v headroom, or where headroom on Windows).

## Cross-tool compatibility

| Tool | MCP Support | Setup |
|------|-------------|-------|
| Claude Code | Native | headroom mcp install |
| Cursor | Supported | Add to Cursor MCP settings |
| Codex | If supported | Configure MCP server |
| Any MCP host | Yes | Point to headroom mcp serve |

## Architecture

For user-managed Serena drift, run headroom mcp reconcile to inspect the current recommendation. Add --adopt only when you want Headroom to replace the Serena entry. If an enabled Claude Code plugin (such as serena from the claude-plugins-official marketplace) also bundles a Serena server, reconcile reports it and prints the claude plugin disable command; Headroom never edits third-party plugins.

### MCP only (no proxy)

The LLM calls headroom_compress on demand. Compression happens locally in the MCP process. Originals are stored in a local CompressionStore with 1-hour TTL.

### MCP + Proxy (full setup)

The proxy compresses all traffic at the HTTP level (before the LLM sees content). MCP tools operate after the LLM receives content. They handle different data and do not double-compress.

headroom_retrieve checks the local store first, then falls back to the proxy's store.
