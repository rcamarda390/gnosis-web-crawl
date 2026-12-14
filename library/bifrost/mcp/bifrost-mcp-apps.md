---
title: "MCP Apps"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/apps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Apps."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-apps-2.md
---

# MCP Apps

> Source: https://docs.getbifrost.ai/mcp/apps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Apps.

> Serve the interactive interfaces of your MCP servers' tools to MCP clients through Bifrost's gateway, while keeping app-only tools away from models.

## Overview

An MCP App is a tool that comes with its own interface. Next to the tool, the server offers a ui:// resource that holds the app's HTML, and an MCP client that supports MCP Apps shows it in the conversation, for example an interactive chart or form instead of a block of text.

Some of an app's tools exist only for its interface, such as a button that refreshes the data the app shows. These app-only tools are meant to be called by the app, never by a model.

A server marks a tool's interface with its ui:// resource in the tool's metadata, and marks a tool app-only by making it visible to the app but not the model. Bifrost also recognises interfaces declared in the OpenAI Apps SDK's form.

Bifrost carries MCP Apps through its [MCP gateway](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md):

* Apps reach clients that can show them. A server's own endpoint serves its app tools and ui:// resources as the server sent them.
* App-only tools never reach a model. They are listed only on a server's own endpoint, to clients that declared MCP Apps support, and never offered to models in chat completions, the Responses API or code mode.
* Servers don't collide. On the shared /mcp endpoint and Virtual MCPs, each server's ui:// resources are kept apart, so two servers that ship apps with the same URI don't overwrite each other.
* Your access rules apply. A virtual key, Virtual MCP or request filter that can't reach a server can't load its apps either.

There is nothing to turn on. Bifrost serves MCP Apps whenever a connected server offers them.

## How apps reach clients

What a caller gets depends on where it connects:

| Where the caller connects | Tools with an interface | App-only tools | ui:// resources |
| - | - | - | - |
| A server's own endpoint, /mcp/<slug> | Listed, with their interface | Listed and callable for clients that declared MCP Apps support | As the server sent them, for example ui://budget/planner.html |
| The shared /mcp endpoint | Listed, with their interface | Never listed | Kept apart per server, for example ui://budget/budget/planner.html |
| A [Virtual MCP](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md) endpoint | Listed, with their interface | Never listed | Kept apart per server |
| Models in chat completions, the Responses API or [code mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md) | Offered as plain tools, without the interface | Never offered | Not offered |

Connect an MCP client to a server's own endpoint, /mcp/<slug>, to use that server's apps in full. The endpoint uses the server's endpoint slug (see [Direct MCP client endpoints](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md)), or /<prefix>/mcp/<slug> under a server.base_path. It accepts the same credentials as /mcp, and the credential must reach that server.

On the shared /mcp endpoint, a client can still show an app's interface for a tool it calls. An app that calls its own app-only tools needs the server's own endpoint.
