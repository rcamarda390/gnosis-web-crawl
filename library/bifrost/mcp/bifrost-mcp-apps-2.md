---
title: "MCP Apps: Which clients show the interface"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/apps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Apps: Which clients show the interface."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-apps.md
  - by-subject/bifrost/mcp/bifrost-mcp-apps-3.md
---

# MCP Apps

> Source: https://docs.getbifrost.ai/mcp/apps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Apps: Which clients show the interface.

## Which clients show the interface

Every caller gets a tool's interface along with the tool. A client that supports MCP Apps and connects on MCP version 2026-07-28, which carries the client's capabilities on every request, gets everything: the interface and the app-only tools. A client on an earlier MCP version can still show an app from a server on an earlier version. From a server on 2026-07-28, the app may not load for it, since Bifrost can pass its MCP Apps support to that server only on 2026-07-28 requests. Either way, app-only tools are served only to 2026-07-28 clients, so an app that calls them won't work in full on an earlier version.

A client that doesn't support MCP Apps shows the tool's result as text instead, since MCP Apps require every tool to return a text result as well.

The server can run any MCP version Bifrost supports. Bifrost declares MCP Apps support to each server when it connects, on 2025-06-18, 2025-11-25 and 2026-07-28 alike, so the server knows it can send its apps. See [Supported Protocol Versions](by-subject/bifrost/mcp/bifrost-mcp-overview.md).

## Tool names apps use

An app calls tools by the names its own server gave them, for example refresh, while Bifrost lists them under the server's name, as budget-refresh. Bifrost accepts both:

* On a server's own endpoint, the server's own name resolves to that server's tool.
* On the shared /mcp endpoint and Virtual MCPs, the server's own name resolves when exactly one server the caller can reach has a tool by that name that models may call. When several do, the call is refused and lists the full names. App-only tools never resolve there.

A tool's full name always takes precedence over a server's own name.

## Who can reach an app

An app is reachable through the same rules as the server's tools: the servers a [virtual key](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md) is assigned to, the servers a [Virtual MCP](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md) draws from, and any [request filters](by-subject/bifrost/mcp/bifrost-mcp-filtering.md). A caller that can't reach a server sees none of its tools, apps or ui:// resources.

A server's resource allow-list also applies to its ui:// resources. Each server exposes all of its resources by default. If you limit what a server exposes, include the ui:// resources of its apps, or clients can't load them.

> [tab] Web UI
>
> 1. Open MCP Servers and select the server.
> 2. Open the Prompts & Resources tab.
> 3. Make sure the app's ui:// resources are among the exposed resources.
> 4. Save the server.
>
>    Prompts and resources tab on an MCP server

> [tab] config.json
>
> Include the app's ui:// resources in resources_to_expose on the server's client_configs[] entry:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "budget",
>         "connection_type": "http",
>         "connection_string": "https://budget.example.com/mcp",
>         "tools_to_execute": ["*"],
>         "resources_to_expose": ["ui://budget/planner.html", "file:///policy.md"]
>       }
>     ]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | resources_to_expose | string\[] | No | Resource URIs and URI templates served through the gateway, including ui:// resources. ["*"] exposes everything and [] exposes nothing. Omitted, a new server exposes everything and an existing server keeps its stored list. |

See [Resources and Prompts](by-subject/bifrost/mcp/bifrost-mcp-resources-and-prompts.md) for how the allow-lists work.

## Code mode

A server in [code mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md) is reached through the code-mode tools on the gateway, including its own endpoint. Its tools aren't listed one by one, so clients see none of its app tools there. Keep a server whose apps you want to serve out of code mode.
