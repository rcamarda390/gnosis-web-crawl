---
title: "Aperture configuration reference: exporters (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: exporters (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-26.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-28.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: exporters (cont. 2).

## exporters (cont. 2)

| Field           | Type   | Required    | Default       | Description                                                                                                                                              |
| --------------- | ------ | ----------- | ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| limit         | int    | No          | 1000        | Maximum number of records per export. Aperture caps this value at 10000 and reduces higher values without a warning.                                   |

## connectors

The connectors section configures outbound integrations, including authenticated MCP servers and HTTP API proxies. Connectors replace the deprecated mcp.servers syntax and add support for authenticated connections and multiple protocols.

\[Missing snippet: aperture\_mcp\_grant\_deprecation\_note.mdx]

> Note:
>
> Connectors are always available and the previous feature flag connectors is deprecated. Aperture still accepts it for backward compatibility, but it has no effect, so you can remove it from your configuration.

```json
{
  "connectors": {
    "servers": {
      "tailnetMCP": {
        "protocol": "mcp",
        "url": "http://mcp-server.example.ts.net:8080/v1/mcp"
      },
      "github": {
        "protocol": "http",
        "url": "https://api.github.com",
        "description": "GitHub REST API (read-only)",
        "auth": {
          "type": "bearer_token",
          "secret": "github_pat_example"
        }
      }
    }
  }
}
```

#### connectors fields

| Field     | Type | Default | Description                                                                                                                                                                                                                        |
| --------- | ---- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| servers | map  | {}    | Map of connector ID to server configuration. The map key is the connector ID, which becomes the name prefix for tools (connectorID_toolname), resources (connectorID-uri), and resource templates (connectorID-uriTemplate). |

#### servers fields

Each entry in the servers map accepts the following fields:
