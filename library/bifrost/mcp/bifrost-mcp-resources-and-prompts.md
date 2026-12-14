---
title: "Resources and Prompts"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/resources-and-prompts.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Resources and Prompts."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-resources-and-prompts-2.md
---

# Resources and Prompts

> Source: https://docs.getbifrost.ai/mcp/resources-and-prompts.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Resources and Prompts.

> Serve the prompts and resources of your MCP servers to MCP clients through Bifrost's gateway, and choose which ones each server exposes.

## Overview

MCP servers can offer more than tools. Prompts are reusable message templates that a user picks in their MCP client, and resources are documents or data the client can read, such as files or records.

Bifrost discovers both from every connected MCP server and serves them through its [MCP gateway](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md), next to tools. An MCP client connected to Bifrost sees the prompts and resources of all the servers it can reach, without connecting to each one.

Key benefits:

* One connection - Clients get prompts and resources from every server through Bifrost.
* Same access rules as tools - A caller reaches a server's prompts and resources when it can reach that server.
* Per-server control - Choose which prompts and resources each server exposes.
* Logged and governed - Reads appear in MCP logs and go through governance, like tool calls.

> [!NOTE]
>
> Prompts and resources are for MCP clients. They are not offered to models in chat completions, the Responses API, or [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md), which use tools only.

## How they appear to clients

| | What a client sees | Example |
| - | - | - |
| Prompts | The server's name, then the prompt's own name, like tools | docs-review for the review prompt on the docs server |
| Resources | The URI the server lists, unchanged | file:///handbook.md |
| Resource templates | The URI template the server lists, unchanged | notes://{id} |

Reads go back to the server that listed the item, and arguments for prompts and templates can be auto-completed when the server supports it.

The ui:// resources of [MCP Apps](by-subject/bifrost/mcp/bifrost-mcp-apps.md) are the exception: on the shared /mcp endpoint and on Virtual MCPs they are kept apart per server (ui://<server>/…).

If two servers list the same resource URI, only one of them serves it, and you cannot choose which. Keep URIs distinct across servers, or hide the duplicate with an allow-list.

## Who can reach them

A caller can use a server's prompts and resources when it can reach that server, by the same rules as tools:

* A [virtual key](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md) reaches the servers assigned to it.
* A [Virtual MCP](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md) endpoint reaches the servers it draws its tools from.
* [Request filters](by-subject/bifrost/mcp/bifrost-mcp-filtering.md) narrow which servers a request reaches.

Access is per server. Virtual keys and Virtual MCPs do not have their own prompt or resource lists, so a caller that reaches a server sees everything that server exposes. Restricting a caller to some of a server's tools does not restrict its prompts or resources.

A server that offers only prompts or resources, with no tools, is served in the same way.
