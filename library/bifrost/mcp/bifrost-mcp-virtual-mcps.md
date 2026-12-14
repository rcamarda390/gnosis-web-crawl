---
title: "Virtual MCPs"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual MCPs."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-2.md
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual MCPs.

> Bundle tools from one or more MCP servers into a single addressable MCP endpoint, assignable to virtual keys.

## Overview

A Virtual MCP (vMCP) is a named bundle of tools drawn from one or more of your MCP servers, exposed as its own MCP endpoint at /mcp/<slug>. Instead of pointing a client at a raw MCP server and hoping it only calls the right tools, you curate a subset once, give it a stable URL, and attach it to the virtual keys that should reach it.

> [!NOTE]
>
> Virtual MCPs were previously called MCP Tool Groups. The feature is now part of open-source Bifrost (it requires [governance](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) to be enabled). Enterprise adds extra scoping on top: see [Virtual MCPs (Enterprise)](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md).

Key benefits:

* One curated endpoint - Group tools from several MCP servers behind a single /mcp/<slug> URL.
* Per-tool selection - Include all tools from a server, or a named subset.
* Stable, immutable slug - The endpoint path is derived from the name (or set explicitly) and never changes, so clients don't break.
* Virtual key scoped - A vMCP is reachable only through the virtual keys it's attached to (enterprise can also grant it through [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md)).
* No extra request latency - Resolution happens against an in-process index, not extra database lookups.
* Master enable / disable - Turn a vMCP off to stop serving it without deleting it or its assignments.

## How it works

A Virtual MCP bundles tools you choose from one or more of your MCP servers. For each server you add, you either expose all of its tools or pick a specific subset. One vMCP can pull from several servers, so a single endpoint can span them.

Each vMCP is served at its own URL, /mcp/<slug> (/<prefix>/mcp/<slug> under a server.base_path; the dashboard's copy button gives the full address), and is reachable only through the virtual keys it's attached to. On enterprise, [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md) can also grant a vMCP (reachable through the profile's auto-allocated keys).

## The endpoint slug

Every vMCP is served at /mcp/<slug>:

* The slug is derived from the name when you don't set one (lowercased, non-alphanumeric runs collapsed to a single -, edges trimmed). "My Cool Tools" becomes my-cool-tools.
* It must be unique across all vMCPs and all direct MCP clients (they share the /mcp/<slug> namespace). A collision on create is auto-suffixed (-2, -3, ...) when derived, or rejected when set explicitly.
* It is immutable after creation. A request that changes it is silently ignored so existing client connections never break.

## Serving

```mermaid theme={null}
flowchart TD
    A["Client connects to<br/>POST/GET /mcp/&lt;slug&gt;"] --> B[Authenticate the virtual key]
    B --> C{Is this vMCP<br/>attached to the key?}
    C -- no --> D[403]
    C -- yes --> E{vMCP enabled?}
    E -- no --> F[Not served]
    E -- yes --> G[Resolve tool specs,<br/>narrow to the key's access]
    G --> H["Expose &lt;client&gt;-&lt;tool&gt; tools<br/>over streamable-HTTP or SSE"]
```

Tools appear to the connected client as <server>-<tool>. App-only tools of [MCP Apps](by-subject/bifrost/mcp/bifrost-mcp-apps.md) are never listed on a vMCP; connect to the server's own endpoint to use them. A disabled vMCP, a slug the key isn't attached to, and a request with no valid key are all rejected. If a source MCP client is later removed, it silently contributes nothing and the rest of the vMCP keeps working.
