---
title: "Code Mode: What the model knows up front"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: What the model knows up front."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-6.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: What the model knows up front.

## What the model knows up front

Code mode keeps every server's tools out of the request, so a model would otherwise learn that a
server exists only by calling listToolFiles, and it has no reason to do that until a user tells it
to look. Bifrost tells it up front which code mode servers the caller can reach, without sending
any of their tools:

* The listToolFiles description ends with a catalogue, one line per server. A server with a
  description shows it; one without shows its tool count and first few tool names.

  ```
  Servers available through code mode:
  - grafana: Dashboards, alerts, Prometheus and Loki queries
  - zoom (8 tools: create_meeting, delete_meeting, get_meeting, get_recording, list_meetings, ...)
  ```

* The server instructions end with one line naming the same servers: as a system message on chat
  requests, in instructions on Responses requests, and in the /mcp initialize response.

  ```
  MCP servers available through code mode: grafana, zoom. Each one is a server: find its tools with listToolFiles and readToolFile, then call them from executeToolCode as <server>.<tool>(...).
  ```

If a model still calls a code mode server as if it were a tool (grafana, grafana.search, or one
of the server's tools by the name it has in code, such as search), or calls a code mode tool in the
wrong case (ListToolFiles), the agent loop answers the call with how to reach it, for example
"grafana is an MCP server available through code mode, so it is not called as a tool. Find its tools
with listToolFiles and readToolFile, then call one from executeToolCode", and the model carries on.
This applies only to a name that is not an MCP tool Bifrost can run and that your request does not
define. A call to a server's tool by its full tool name follows the usual
[auto-execution](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) rules, so it is returned to you when that tool is not set to run
automatically. A tool your request defines under that name is left alone and returned to you as
before.

## What the model knows up front (cont. 1)

Both are built per caller, from the same visibility rules as the tools: a server a virtual key,
x-bf-mcp-include-clients or a Virtual MCP does not grant is never named, and server_type_on_slug
is followed on /mcp/<slug>. They list up to 30 servers and count the rest. The text stays the
same while the reachable servers, their descriptions and, for a server without a description, its
listed tool names stay the same. A request that reaches no code mode server is unchanged.

Set a server's description on the client: the Description field in the MCP client sheet, or
description in config.json and the API. Keep it to one line saying what the server is for; it is
at most 200 characters, and is sent to the model on every request that reaches the server.

```json theme={null}
{
  "name": "grafana",
  "description": "Dashboards, alerts, Prometheus and Loki queries",
  "is_code_mode_client": true
}
```

## 1. listToolFiles

Lists all available virtual .pyi stub files for connected code mode servers. Its description
carries the catalogue above.

Example output (Server-level binding):

```
servers/
  youtube.pyi
  filesystem.pyi
```

Example output (Tool-level binding):

```
servers/
  youtube/
    search.pyi
    get_video.pyi
  filesystem/
    read_file.pyi
    write_file.pyi
```
