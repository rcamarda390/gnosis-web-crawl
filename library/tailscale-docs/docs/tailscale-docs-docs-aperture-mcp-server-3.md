---
title: "MCP server proxying: Step 2: Grant access to MCP tools (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/mcp-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MCP server proxying: Step 2: Grant access to MCP tools (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-4.md
---

# MCP server proxying

> Source: https://tailscale.com/docs/aperture/mcp-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP server proxying: Step 2: Grant access to MCP tools (cont. 1).

## Step 2: Grant access to MCP tools (cont. 1)

Refer to the [grants configuration reference][docs-aperture-grants] for the full grants syntax, or follow the [grant access to MCP tools][docs-grant-mcp-tool-access] guide for a step-by-step walkthrough.

\[Missing snippet: aperture\_grant\_dst\_note.mdx]

## Step 3: Connect an MCP client

Configure your MCP client (the AI agent host) to use the Aperture URL as the MCP server endpoint. For example, in an MCP client configuration file:

```json
{
  "mcpServers": {
    "aperture": {
      "url": "http://<aperture-hostname>/v1/mcp"
    }
  }
}
```

Replace <aperture-hostname> with the [MagicDNS][docs-magicdns] name of your Aperture gateway.

Aperture automatically detects whether the client uses Streamable HTTP (the current MCP protocol) or legacy SSE and responds with the appropriate transport.

## Step 4: Verify the connection

Connect your MCP client to http://<aperture-hostname>/v1/mcp and list available tools. The tool list should include prefixed names from all configured servers (for example, docs_search, remote_get_user).

## System tools

MCP clients receive registered tools from the aperture system connector with the aperture_ prefix. The connector is present on every gateway, but the tools a client can list or call depend on registration and matching grants. Refer to [System connectors][docs-system-connectors] for the complete inventory and availability conditions.

The shipped default label:system grant provides access to registered system tools. Grant patterns use unprefixed names, such as aperture/tools/list_connectors or aperture/tools/web_search.

## Common scenarios

The following sections describe common tasks related to MCP server proxying.

## Enable legacy MCP server registration

Legacy MCP server registration lets MCP servers register themselves with Aperture at runtime instead of being configured statically. Set accept_registrations to true in the mcp section. This is separate from OAuth dynamic client registration. Refer to the [registration reference][docs-legacy-mcp-registration].

```json
{
  "mcp": {
    "accept_registrations": true,
    "servers": {}
  }
}
```

When dynamic registration is enabled, remote servers register by sending a POST request to /v1/mcp/register with a JSON body containing their URL:

```shell
curl -X POST http://<aperture-hostname>/v1/mcp/register \
  -H "Content-Type: application/json" \
  -d '{"url": "http://my-mcp-server:8080/v1/mcp"}'
```

Aperture checks that the URL uses http or https and includes a host. It then attempts to fetch capabilities. A failed fetch logs a warning but does not reject registration: the response is still HTTP 200. If accept_registrations is false, the endpoint returns HTTP 403. Each dynamically registered server receives a sequential ID such as auto1 or auto2, and its tools use that prefix, for example auto1_search.

> Warning:
>
> The registration endpoint requires Tailscale authentication, the same as all other Aperture endpoints. The registering server must be accessible through the tailnet.
>
> The registering server must keep the HTTP connection to /v1/mcp/register open. When the server closes the connection, Aperture automatically unregisters all of its tools and resources.

You can combine static servers and dynamic registration in the same configuration. Static servers are always available, while dynamically registered servers come and go as they connect and disconnect.
