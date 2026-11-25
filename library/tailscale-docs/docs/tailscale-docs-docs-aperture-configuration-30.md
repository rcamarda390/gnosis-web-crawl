---
title: "Aperture configuration reference: connectors (cont. 5)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: connectors (cont. 5)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-29.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-31.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: connectors (cont. 5).

## connectors (cont. 5)

| Type                        | Required fields                           | Description                                                                                                                                                                                                                                     |
| --------------------------- | ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| oauth2_authorization_code | client_id, auth_url, token_url      | Per-user OAuth 2.0 consent flow. Optional client_secret (not required for PKCE-only), scopes, and auth_params.                                                                                                                            |
| oauth2_dcr                | url                                     | Per-user OAuth 2.0 consent flow using dynamic client registration. Aperture discovers the authorization server and registers a client at runtime, so no client_id, auth_url, or token_url is needed. Optional scopes and auth_params. |

The following example shows a connector with OAuth 2.0 client credentials authentication:

```json
{
  "connectors": {
    "servers": {
      "analytics": {
        "protocol": "mcp",
        "url": "https://analytics.example.com/v1/mcp",
        "auth": {
          "type": "oauth2_client_credentials",
          "client_id": "aperture-analytics",
          "client_secret": "secret-example",
          "token_url": "https://auth.example.com/oauth2/token",
          "scopes": ["read:data"]
        }
      }
    }
  }
}
```

#### HTTP connectors

## connectors (cont. 6)

When protocol is "http", Aperture acts as an authenticated reverse proxy. Aperture forwards requests sent to /v1/connectors/<id>/<path> to the connector's upstream URL and injects credentials automatically. When at least one HTTP connector is configured, Aperture registers an aperture_list_connectors MCP tool so that AI models can discover available HTTP connectors.

> Warning:
>
> The authentication credentials configured on an HTTP connector are shared by all users with a matching connectors grant. Users must have a grant matching "connectorID/proxy" or a broader pattern like "connectorID/**" to access the proxy endpoint. Use the narrowest possible credential scope, preferably read-only. Do not put sensitive information in description or context. The aperture_list_connectors tool returns these fields to users who can call it.

#### Migration from mcp.servers

The connectors section replaces the deprecated mcp.servers syntax. At load time, Aperture automatically folds legacy mcp.servers entries into connectors.servers with protocol: "mcp" and no authentication. Both sections can coexist during migration, but connector IDs must be unique across both. Aperture rejects duplicate IDs at load time.

Consider the following mcp.servers entry:

```json
"mcp": { "servers": { "docs": { "url": "http://mcp-server.example.ts.net:8185/v1/mcp" } } }
```

The equivalent connectors entry is:

```json
"connectors": { "servers": { "docs": { "protocol": "mcp", "url": "http://mcp-server.example.ts.net:8185/v1/mcp" } } }
```

For the full connectors schema and per-category grant reference, refer to the [connectors reference][docs-aperture-connectors-reference].
