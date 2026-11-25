---
title: "Aperture"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-2.md
---

# Aperture

> Source: https://tailscale.com/docs/aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture.

Last validated Sep 28, 2026

[Start using Aperture](https://aperture.tailscale.com/)

\[Missing snippet: aperture\_terms.mdx]

Aperture by Tailscale is a centralized AI gateway that secures, monitors, and routes LLM requests across your organization. Aperture uses [Tailscale's identity layer][docs-tailscale-identity] to automatically authenticate users, eliminating the need to distribute shared provider API keys. Configure compatible clients to route requests through your Aperture gateway to upstream LLM providers such as OpenAI, Anthropic, and Google.

Aperture has two web interfaces. Use [Chat][docs-chat] to talk to models, connect your tools, and review your own usage. Administrators use the [admin dashboard][docs-admin-dashboard] to configure the gateway and review organization-wide activity.

## Understand Aperture

Explore the following topics to understand what Aperture does, how it authenticates users, routes requests, and captures telemetry.

[What is Aperture?](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture.md) — Aperture by Tailscale is an AI agent that works with the machines in your tailnet, backed by a gateway that routes LLM requests through your Tailscale identity.

[How Aperture works](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works.md) — Understand how Aperture uses Tailscale identity, model-based routing, and telemetry to secure and monitor LLM requests.

## Set up Aperture

Sign up, configure your LLM providers, connect external tools and APIs, and set up your first clients.

[Get started with Aperture](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-get-started.md) — Sign up for Aperture, configure a provider, and send your first request.

[Aperture CLI](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md) — Use the Aperture CLI to discover, configure, and run coding agents that connect through your Aperture gateway.

[Connect devices outside your tailnet](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connect-outside-tailnet.md) — Connect devices that are not in your tailnet to your Aperture gateway using an Aperture CLI bridge or ts-unplug.

[Set up LLM providers](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-set-up-providers.md) — Configure upstream LLM providers so Aperture can route requests and inject authentication on behalf of your users.

[Set up LLM clients](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-use-your-tools.md) — Configure LLM clients to route requests through Aperture.

[Set up the chat UI](https://tailscale.com/docs/aperture/how-to/set-up-chat-ui) — Configure models, curate the model picker, and manage access to the Aperture Chat interface.

[Chat](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-chat.md) — Chat with models, use connected tools, and review your own Aperture usage in one web interface.

[MCP server proxying](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server.md) — Aggregate tools and resources from remote MCP servers through Aperture with identity-based access control.

[Connectors](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connectors.md) — Find Aperture connector setup guides, the public provider catalog, authentication types, system tools, and configuration reference.

## Manage access and spending

Control which users and models are available, set spending limits, and configure Aperture's behavior.

[Aperture configuration reference](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md) — Reference for Aperture configuration fields, defaults, and validation errors.

[Aperture admin dashboard](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-admin-dashboard.md) — Use the Aperture admin dashboard to monitor organization-wide activity, manage access and spending, and configure your Aperture gateway.

[Control AI access](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-control-access.md) — Manage who can access Aperture and which models they can use.

[Manage AI spending](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-manage-spending.md) — Set budgets, buy tokens, control per-user spending limits, and monitor quota balances in Aperture.
