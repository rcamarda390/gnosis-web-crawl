---
title: "MCP server proxying: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/mcp-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MCP server proxying: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-4.md
---

# MCP server proxying

> Source: https://tailscale.com/docs/aperture/mcp-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP server proxying: Limitations.

## Limitations

MCP server proxying has the following limitations:

* Capability updates are not immediate: Aperture periodically detects capability changes from remote servers. There can be a short delay before added or removed tools become available to clients. Connectors using oauth2_authorization_code load capabilities for each user when they start a session or request a capability refresh.
* Grant enforcement: Aperture enforces grants at both listing and invocation time. Users can access only the tools and resources their grants permit, and Aperture rejects tools/call and resources/read requests that do not match a grant with an "unknown tool" or "unknown resource" error.

## Troubleshooting

Use the following sections to diagnose and resolve common issues with MCP server configuration.

## MCP tools do not appear

If tools from a configured MCP server are not visible:

1. Verify the URL in your configuration is correct and the MCP server is running.
2. Check that the MCP server is reachable from the Aperture host. Test with curl -v <your-mcp-server-url> from the Aperture host.
3. Verify your grants include connectors patterns (or the deprecated mcp_tools patterns) that match the server and tool names. Without grants, users cannot access any MCP tools.

## Connection refused or host not found

These errors indicate the MCP server URL is unreachable.

* Connection refused: The server is not running or is not listening on the configured port.
* Host not found: The hostname cannot be resolved. For tailnet hostnames, verify the MCP server device is connected to the tailnet and check with tailscale status.

## Tools appear and then disappear

If tools are briefly visible and then become unavailable, the remote MCP server is likely crashing or restarting. Aperture automatically unregisters tools when a remote server becomes unreachable and re-registers them when the server recovers.

## Legacy MCP server registration fails

If remote servers cannot register dynamically:

1. Verify accept_registrations is set to true in your mcp configuration.
2. Make sure the remote server sends a valid POST request to /v1/mcp/register with a JSON body containing {"url": "<mcp-server-url>"}.
3. The remote server must keep the HTTP connection open after registration. If the connection closes, Aperture unregisters the server's tools immediately.

## Tool calls time out

If tool calls fail with timeout errors, the remote MCP server is taking too long to respond. Aperture retries tool calls once on connection errors. Check the remote server's performance and make sure it can respond within a reasonable time.

[docs-aperture-connectors-config]: /docs/aperture/configuration#connectors

[docs-aperture-connectors]: /docs/aperture/connectors

[docs-aperture-get-started]: /docs/aperture/get-started

[docs-aperture-grants]: /docs/aperture/configuration#grants

[docs-aperture-mcp-config]: /docs/aperture/configuration#mcp

[docs-connectors-reference-dcr]: /docs/aperture/connectors/authentication#dynamic-client-registration-oauth2_dcr

[docs-grant-by-label]: /docs/aperture/how-to/grant-connector-access-by-label

[docs-grant-mcp-tool-access]: /docs/aperture/how-to/grant-mcp-tool-access

[docs-magicdns]: /docs/features/magicdns

[docs-tailnet]: /docs/concepts/tailnet

[xt-mcp-spec]: https://modelcontextprotocol.io/specification

[docs-connector-authentication]: /docs/aperture/connectors/authentication

[docs-legacy-mcp-registration]: /docs/aperture/connectors/reference#legacy-mcp-server-registration

[docs-system-connectors]: /docs/aperture/connectors/system-connectors
