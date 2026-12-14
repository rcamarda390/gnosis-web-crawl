---
title: "MCP Apps: Logs"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/apps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Apps: Logs."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-apps.md
  - by-subject/bifrost/mcp/bifrost-mcp-apps-2.md
---

# MCP Apps

> Source: https://docs.getbifrost.ai/mcp/apps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Apps: Logs.

## Logs

Every call from an app is recorded in MCP Logs like any other tool call, including calls to app-only tools that Bifrost refuses. A call by a server's own tool name that Bifrost can't resolve on the shared /mcp endpoint or a Virtual MCP is refused before it runs, and isn't logged. Open the entry and expand More details to see what Bifrost knew about the call, under MCP Apps:

| Marker | Meaning |
| - | - |
| Caller hosts MCP Apps | The client declared MCP Apps support. |
| App-only tool | The tool is meant for the app's interface only. |
| Opens ui://… | The tool comes with an interface, at this resource. |
| Called as <name> | The client called the tool by its server's own name. |

MCP log entry showing MCP Apps markers

## Troubleshooting

### The app doesn't show in the client

* The client connects to a Virtual MCP or the shared /mcp endpoint. Connect it to the server's own endpoint, /mcp/<slug>, to use the app in full.
* The client doesn't support MCP Apps. It shows the tool's text result instead.
* The app calls app-only tools, and the client isn't on MCP 2026-07-28. App-only tools are hidden from it, so the app can't work in full. Check that the client supports the newest MCP version.
* The server's resource allow-list leaves out the app's ui:// resource. Add it to the exposed resources.
* The server is in code mode. Its app tools aren't listed on the gateway.

### An app-only tool isn't found

App-only tools are listed and callable only on the server's own endpoint, for clients that declared MCP Apps support. Models, the shared /mcp endpoint and Virtual MCPs never reach them.

### A call by the tool's short name is refused

On the shared /mcp endpoint or a Virtual MCP, there are two causes:

* More than one server you can reach has a tool by that name. Call it by its full name, such as budget-refresh, or connect to the server's own endpoint.
* The only match is an app-only tool. App-only tools work only on the server's own endpoint, whatever name you call them by. Connect the client to /mcp/<slug>.

## Next Steps

> [card] [Resources and Prompts](by-subject/bifrost/mcp/bifrost-mcp-resources-and-prompts.md)
>
> Serve your servers' prompts and resources

> [card] [Virtual MCPs](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md)
>
> Bundle servers behind one endpoint

> [card] [Gateway Authentication](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md)
>
> Connect MCP clients to Bifrost

> [card] [Code Mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)
>
> Let models call tools through code
