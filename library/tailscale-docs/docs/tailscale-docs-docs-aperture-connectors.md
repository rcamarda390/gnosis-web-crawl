---
title: "Connectors"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/connectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connectors."
relates_to:
---

# Connectors

> Source: https://tailscale.com/docs/aperture/connectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connectors.

Last validated Sep 29, 2026

Connectors let Aperture reach external [MCP][xt-mcp-spec] servers and HTTP APIs through a single authenticated gateway. Aperture handles credentials, request proxying, and access control, so agents do not need separate service connections. Connectors complement [providers][docs-aperture-set-up-providers]: providers route model requests, and connectors route tool calls and API requests.

The MCP servers and HTTP APIs you connect to are third-party services. When Aperture forwards requests and credentials to them, their handling of that data is governed by your agreement with each service, not your agreement with Tailscale.

## Set up connectors

[Get started with connectors](https://tailscale.com/docs/aperture/connectors/get-started) — Add a connector, grant access, and verify the connection in Aperture.

[Add a verified connector](https://tailscale.com/docs/aperture/connectors/add-verified-connector) — Configure a verified connector such as Salesforce or Slack from Aperture's Add connector menu, supplying OAuth client credentials when required.

[Set up an authenticated MCP connector](https://tailscale.com/docs/aperture/connectors/set-up-authenticated-mcp-connector) — Connect Aperture to an MCP server that requires authentication using a shared bearer token or OAuth 2.0 client credentials.

[Set up an HTTP API connector](https://tailscale.com/docs/aperture/how-to/set-up-http-api-connector) — Configure Aperture to proxy requests to an upstream REST API with automatic credential injection.

[Set up a per-user OAuth 2.0 connector](https://tailscale.com/docs/aperture/how-to/set-up-per-user-oauth2-connector) — Connect Aperture to an external service that requires individual user consent using the OAuth 2.0 authorization code flow.

[Grant access to MCP tools](https://tailscale.com/docs/aperture/how-to/grant-mcp-tool-access) — Configure Aperture grants to control which connector capabilities users can access, including MCP tools, resources, templates, and HTTP proxy access.

[Grant connector access by label](https://tailscale.com/docs/aperture/how-to/grant-connector-access-by-label) — Label Aperture connectors and grant access by label so a single grant covers every connector in a group instead of naming each connector ID.

[Built-in connectors](https://tailscale.com/docs/aperture/connectors/built-in-connectors) — Set up built-in connectors to provision tailnet nodes and run commands over Tailscale SSH.

## Use connectors

[Use a connector](https://tailscale.com/docs/aperture/connectors/use-a-connector) — Authorize a connector, discover and call its tools, and reconnect when access expires.

## Understand connectors

[How connectors work](https://tailscale.com/docs/aperture/connectors/how-connectors-work) — Understand how Aperture connectors give agents tools and APIs, how they relate to providers, and how authentication and access control apply.

[Kinds of connector](https://tailscale.com/docs/aperture/connectors/kinds-of-connector) — Aperture has five kinds of tool integration. They differ by who runs the tool and who can reach it, which determines their configuration, grants, and failure behavior.

[System connectors](https://tailscale.com/docs/aperture/connectors/system-connectors) — Understand the \aperture\ system connector, conditional tool availability, HTTP connector discovery, and grant-based access.

## Reference

Use the catalog to choose a provider, the authentication topic to configure upstream credentials, and the reference for connector fields and protocol behavior.

[Connectors catalog](https://tailscale.com/docs/aperture/connectors/catalog) — Find public verified connector providers, defaults, and prerequisites, plus the configured built-in connectors and Aperture system connector.

[Connector authentication](https://tailscale.com/docs/aperture/connectors/authentication) — Choose connector upstream authentication, look up all six authentication types, and understand per-user OAuth callbacks, consent, and token lifecycle.

[Aperture connectors reference](https://tailscale.com/docs/aperture/connectors/reference) — Reference for Aperture connector configuration fields, labels, access statuses, MCP and HTTP protocol behavior, grants, legacy MCP server registration, and migration.

[docs-aperture-set-up-providers]: /docs/aperture/set-up-providers

[xt-mcp-spec]: https://modelcontextprotocol.io/specification
