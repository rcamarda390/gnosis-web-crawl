---
title: "How Aperture works: Outbound integrations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/how-aperture-works.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Aperture works: Outbound integrations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works-3.md
---

# How Aperture works

> Source: https://tailscale.com/docs/aperture/how-aperture-works.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Aperture works: Outbound integrations.

## Outbound integrations

Beyond routing LLM requests, Aperture proxies connections to external MCP servers and HTTP APIs through connectors. This extends the gateway model from inbound AI traffic to outbound tool and service access.

Connectors support two protocols. With the mcp protocol, Aperture acts as an MCP server to clients and as an MCP client to remote MCP servers. Clients discover available tools through Aperture's MCP tool list without needing direct access to the remote server. With the http protocol, Aperture functions as an authenticated reverse proxy to REST APIs, forwarding requests and injecting the required credentials.

Authentication follows the same centralized model as LLM providers. An administrator configures credentials for each connector once in the Aperture configuration. When a user or agent makes a request through a connector, Aperture injects the appropriate authentication headers automatically. For most connectors, individual users do not need separate credentials configured in their local tools. Connectors using per-user OAuth 2.0 (oauth2_authorization_code) require each user to complete a one-time authorization flow through the Aperture UI, but the resulting tokens are managed by Aperture, not the user's local tools.

For detailed setup instructions, refer to the [connectors feature guide][docs-aperture-connectors] for HTTP API proxying and [MCP server proxying][docs-aperture-mcp-server] for MCP-specific configuration.

## Next steps

* [Get started with Aperture][docs-aperture-get-started]: sign up, configure providers, and connect your first LLM client.
* [Control AI access][docs-aperture-control-access]: set up grants that define which models each user can access.
* [How Aperture grants work][docs-aperture-how-grants-work]: understand deny-by-default access, additive grants, and how Aperture resolves precedence.
* [Observe and export AI usage][docs-aperture-observe-and-export]: access dashboards and export usage data.
* [Set up connectors][docs-aperture-connectors]: configure outbound integrations with MCP servers and HTTP APIs.
* [Privacy and data retention][docs-aperture-privacy]: choose what the gateway stores and review where request content can go.

[docs-aperture-chat-sessions]: /docs/aperture/reference/chat#sessions

[docs-aperture-connect-outside-tailnet]: /docs/aperture/connect-outside-tailnet

[docs-aperture-connectors]: /docs/aperture/connectors

[docs-aperture-control-access]: /docs/aperture/control-access

[docs-aperture-dashboard-admin-logs]: /docs/aperture/reference/dashboard-admin#logs

[docs-aperture-get-started]: /docs/aperture/get-started

[docs-aperture-grant-model-access]: /docs/aperture/how-to/grant-model-access#grant-access-to-tagged-devices

[docs-aperture-hook-metadata]: /docs/aperture/configuration#hook-metadata

[docs-aperture-how-grants-work]: /docs/aperture/how-grants-work

[docs-aperture-incorrect-user-identity]: /docs/aperture/troubleshooting#all-sessions-appear-to-come-from-the-same-user

[docs-aperture-mcp-server]: /docs/aperture/mcp-server

[docs-aperture-model-aliases]: /docs/aperture/model-aliases#how-aliases-resolve

[docs-aperture-observe-and-export]: /docs/aperture/observe-and-export

[docs-aperture-privacy]: /docs/aperture/privacy-and-data-retention

[docs-aperture-provider-compatibility]: /docs/aperture/reference/supported-providers-clients

[docs-provider-flags]: /docs/aperture/provider-compatibility#compatibility-flags

## Next steps (cont. 1)

[docs-tags]: /docs/features/tags

[docs-tailscale-identity]: /docs/concepts/tailscale-identity
