---
title: "MCP server proxying: Step 1: Configure MCP servers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/mcp-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MCP server proxying: Step 1: Configure MCP servers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-3.md
---

# MCP server proxying

> Source: https://tailscale.com/docs/aperture/mcp-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP server proxying: Step 1: Configure MCP servers.

## Step 1: Configure MCP servers

\[Missing snippet: aperture\_admin\_nav.mdx] Add a connectors section to your configuration with one or more remote servers. Each connector can include optional description and context fields. description is a human-readable label shown in the UI. context accepts a plain string or JSON. For granted HTTP connectors, Aperture surfaces both fields to models through aperture_list_connectors.

```json
{
  "connectors": {
    "servers": {
      "analytics": {
        "protocol": "mcp",
        "url": "https://analytics.example.com/v1/mcp",
        "description": "Internal analytics MCP server",
        "context": "Use this connector to query product analytics data. Returns JSON with metrics for DAU, MAU, and revenue."
      }
    }
  }
}
```

> Warning:
>
> For granted HTTP connectors, description and context are returned by aperture_list_connectors to users who can invoke that tool. They are not automatically included in MCP tool discovery. Do not include secrets or sensitive information.

Each key in the servers map is a server ID that Aperture uses as a name prefix. For a connector named docs:

* Tools from the docs server are prefixed with docs_ (for example, a tool named search becomes docs_search).
* Resources use a hyphen instead of an underscore (for example, docs-files://readme.md).

Name prefixing prevents collisions when multiple servers expose tools with the same name. Clients receive the prefixed names and Aperture automatically strips the prefix when forwarding calls to the remote server.

#### Legacy syntax

The mcp.servers syntax is deprecated. New configurations should use the connectors syntax shown above. Refer to the [connectors feature guide][docs-aperture-connectors] for migration details.

```json
{
  "mcp": {
    "servers": {
      "docs": {
        "url": "http://docs.example.ts.net:8185/v1/mcp"
      },
      "remote": {
        "url": "http://mcp-server.example.ts.net:8080/v1/mcp"
      }
    }
  }
}
```

## Step 1: Configure MCP servers (cont. 1)

> Tip:
>
> The Aperture host uses its tailnet HTTP client for connections to remote MCP servers, so you can use tailnet hostnames (for example, http://mcp-server.example.ts.net:8080/v1/mcp) without additional network configuration.

## Step 2: Grant access to MCP tools

Aperture is deny-by-default. Without MCP grants, users cannot access any MCP capabilities. Add MCP grants in the grants section of your configuration.

MCP grants use the connectors field with "connectorID/category/resource" FQN glob patterns, or with label:<name> patterns that match connectors by label. The following example grants all users tools from the aperture system connector through the system label, which is the grant a new Aperture gateway ships with, plus all tools from the docs connector:

```json
{
  "grants": [
    {
      "src": ["*"],
      "app": {
        "tailscale.com/cap/aperture": [
          {"connectors": ["label:system"]},
          {"connectors": ["docs/tools/*"]}
        ]
      }
    }
  ]
}
```

You can use * to match any characters within a single path segment (it does not cross /) and ** to match zero or more segments. For example:

* "docs/tools/search" matches the search tool from the docs connector.
* "docs/tools/*" matches all tools from the docs connector.
* "docs/" matches all capabilities (tools, resources, templates) from the docs connector.
* "" matches all capabilities from all connectors.

A label:<name> pattern is matched exactly instead of expanded as a glob, and it grants every category and resource of each connector with that label. Use labels for connector-level policy and FQN patterns for tool-level access. Refer to [Grant connector access by label][docs-grant-by-label].

Aperture checks grants when clients list available tools and resources, and enforces them at invocation time. Users can only access the items their grants permit.

> Note:
>
> The deprecated mcp_tools and mcp_resources grant fields continue to work for backward compatibility with the "server/item" pattern syntax. New configurations should use the connectors field.
