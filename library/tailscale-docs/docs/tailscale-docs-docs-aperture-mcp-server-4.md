---
title: "MCP server proxying: Connect with per-user OAuth authorization"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/mcp-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MCP server proxying: Connect with per-user OAuth authorization."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-5.md
---

# MCP server proxying

> Source: https://tailscale.com/docs/aperture/mcp-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP server proxying: Connect with per-user OAuth authorization.

## Connect with per-user OAuth authorization

The oauth2_authorization_code auth type enables per-user OAuth flows. Each user completes their own authorization and Aperture manages tokens per-user.

```json
{
  "connectors": {
    "servers": {
      "salesforce": {
        "protocol": "mcp",
        "url": "https://api.salesforce.com/platform/mcp/v1/platform/sobject-all",
        "auth": {
          "type": "oauth2_authorization_code",
          "client_id": "your-client-id",
          "auth_url": "https://login.salesforce.com/services/oauth2/authorize",
          "token_url": "https://login.salesforce.com/services/oauth2/token",
          "scopes": ["mcp_api", "refresh_token"]
        }
      }
    }
  }
}
```

Per-user OAuth uses lazy population: tools do not appear until the user completes the OAuth flow.

For scheme-specific fields, callback selection, and token behavior, refer to [Connector authentication][docs-connector-authentication].

For MCP servers that support dynamic client registration, use the [oauth2_dcr][docs-connectors-reference-dcr] auth type instead. Aperture discovers the authorization server and registers a client at runtime, so you supply only the server url with no client_id, auth_url, or token_url.

## HTTP API connectors

Aperture can also proxy HTTP API requests through connectors with protocol: "http". These connectors act as authenticated reverse proxies that inject credentials into outgoing requests.

HTTP connectors are accessed through /v1/connectors/<id>/<path> rather than /v1/mcp. Agents discover HTTP connectors they can access by calling the [aperture_list_connectors system tool][docs-system-connectors].

```json
{
  "connectors": {
    "servers": {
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

Refer to the [connectors feature guide][docs-aperture-connectors] for full documentation on HTTP API connectors, including supported auth types and access control.

## MCP configuration reference

Refer to the [Aperture configuration reference][docs-aperture-mcp-config] for the full mcp configuration syntax. The following sections describe how Aperture handles transport detection and server availability.

For connector configuration and HTTP protocol behavior, refer to the [connectors configuration reference][docs-aperture-connectors-config]. For upstream credentials, refer to [Connector authentication][docs-connector-authentication].

### Transport auto-detection

Aperture automatically detects whether each remote MCP server supports Streamable HTTP (the current protocol) or legacy SSE. When connecting to a remote server, Aperture tries Streamable HTTP first and falls back to SSE if the server does not support it. Remote servers can be upgraded to a later protocol version without restarting Aperture.

The same auto-detection applies to clients connecting to Aperture's /v1/mcp endpoint. Aperture serves both Streamable HTTP and legacy SSE clients.

### Capability updates

Aperture periodically checks configured remote MCP servers for capability changes. When a server adds or removes tools or resources, Aperture updates the capabilities available to connected clients.

If a remote server becomes unavailable, its tools and resources remain unavailable until the server recovers. Aperture makes them available again after recovery.

Servers using oauth2_authorization_code authentication load capabilities for each user when they start a session. Users can request current capabilities by opening the connector in Chat Connectors and selecting Refresh tools. This request contacts the upstream server and can return connection errors.
