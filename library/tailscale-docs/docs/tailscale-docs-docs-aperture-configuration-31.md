---
title: "Aperture configuration reference: mcp"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: mcp."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-30.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-32.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: mcp.

## mcp

> Note:
>
> The mcp.servers syntax is deprecated. Use the [connectors][ar-connectors-section] section instead, which supports the same functionality plus authenticated connections and the http protocol. Aperture retains the mcp section for backward compatibility and for the accept_registrations field, which has no connectors equivalent.

The mcp section configures MCP (Model Context Protocol) server proxying. Aperture connects to remote MCP servers, aggregates their tools, resources, and resource templates, and exposes them through a single /v1/mcp endpoint. Refer to [MCP server proxying][docs-aperture-set-up-mcp-servers] for setup instructions and troubleshooting.

```json
{
  "mcp": {
    "accept_registrations": true,
    "servers": {
      "docs": {
        "url": "http://mcp-server.example.ts.net:8185/v1/mcp"
      }
    }
  }
}
```

#### mcp fields

## mcp (cont. 1)

| Field                  | Type    | Default | Description                                                                                                                                                                                                                                                                         |
| ---------------------- | ------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| accept_registrations | boolean | false | Allow backends to register dynamically through POST /v1/mcp/register. Backends send a POST request with {"url": "http://..."} and keep the connection open. Tools are unregistered when the connection closes. This field has no connectors equivalent.                     |
| servers              | map     | {}    | Map of server ID to server configuration. Deprecated: use connectors.servers instead. The map key is the server ID, which becomes the name prefix for tools (serverID_toolname), resources (serverID-uri), and resource templates (serverID-uriTemplate) from that backend. |

#### servers fields

Each entry in the servers map accepts the following fields:

| Field | Type   | Required | Description                                                                                |
| ----- | ------ | -------- | ------------------------------------------------------------------------------------------ |
| url | string | Yes      | The MCP server endpoint URL (for example, http://mcp-server.example.ts.net:8185/v1/mcp). |

## database

The database section configures data storage behavior, including retention policies and header filtering for captured request and response data.

```json
{
  "database": {
    "save_raws": false,
    "keep_encrypted_blobs": false,
    "retention": {
      "duration": "30d",
      "require_export": false,
      "purge": ["captures"]
    }
  }
}
```

#### database fields
