---
title: "What is Aperture?: FAQ (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/what-is-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Aperture?: FAQ (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture-5.md
---

# What is Aperture?

> Source: https://tailscale.com/docs/aperture/what-is-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Aperture?: FAQ (cont. 1).

## FAQ (cont. 1)

Can I use Aperture with providers not listed in the documentation?

You can configure providers that expose an OpenAI-compatible /v1/chat/completions endpoint, such as Groq, Together AI, Fireworks, Mistral, DeepSeek, and Perplexity. These are examples of the generic configuration path, not individually verified integrations. Tailscale does not test or guarantee compatibility with every OpenAI-compatible provider. Refer to [set up an OpenAI-compatible provider][docs-use-openai-compatible-provider] for the configuration steps.

Can I use Aperture with self-hosted LLMs?

Yes, you can proxy self-hosted LLMs with Aperture without exposing the endpoints to the public internet.
Refer to [set up a self-hosted provider][docs-use-self-hosted] for servers reachable from the Aperture gateway, either locally or over your tailnet.

Can I use Aperture in CI/CD environments, such as GitHub Actions?

Yes, as long as you can run Tailscale. Aperture works in common containerized environments such as GitHub Actions without needing to expose either the agent or the gateway to the public internet.

Can I use Aperture with several tailnets?

Yes, you can [connect to Aperture from another tailnet][docs-aperture-connect-outside-tailnet] using an Aperture CLI bridge or [ts-unplug][xt-gh-ts-plug]. You can also use either method to connect from environments that aren't in a tailnet at all.

Can I use Aperture to connect AI agents to external APIs and MCP servers?

Yes. Aperture supports [connectors][docs-aperture-connectors] that proxy connections to remote MCP servers and HTTP APIs. Aperture injects authentication automatically, so agents access external services without managing individual credentials. Refer to [MCP server proxying][docs-aperture-mcp-server] for MCP-specific setup and the [connectors][docs-aperture-connectors] topic for HTTP API proxying.

## Related resources

* [How Aperture works][docs-aperture-how-aperture-works]: a deeper look at request routing, telemetry capture, and session tracking.
* [Get started with Aperture][docs-aperture-get-started]: sign up, configure providers, and connect your first LLM client.
* [Supported providers and clients][docs-aperture-provider-compatibility]: provider and client inventories, API formats, and setup requirements.
* [Connect from outside the tailnet][docs-aperture-connect-outside-tailnet]: use an Aperture CLI bridge or ts-unplug to connect clients that aren't in the tailnet.

[ar-limitations]: #limitations

[docs-aperture-admin-logs]: /docs/aperture/reference/dashboard-admin#logs

[docs-aperture-admin-usage]: /docs/aperture/reference/dashboard-admin#usage-overview

[docs-aperture-bucket-lifecycle]: /docs/aperture/configuration#bucket-lifecycle

[docs-aperture-built-in-connectors]: /docs/aperture/connectors/built-in-connectors

[docs-aperture-chat-sessions]: /docs/aperture/reference/chat#sessions

[docs-aperture-chat-usage]: /docs/aperture/reference/chat#usage

[docs-aperture-chat]: /docs/aperture/reference/chat

[docs-aperture-configuration]: /docs/aperture/configuration

[docs-aperture-connect-outside-tailnet]: /docs/aperture/connect-outside-tailnet

[docs-aperture-connectors]: /docs/aperture/connectors

[docs-aperture-export-s3]: /docs/aperture/how-to/export-usage-data-to-s3

[docs-aperture-get-started]: /docs/aperture/get-started

[docs-aperture-guardrails]: /docs/aperture/guardrails

[docs-aperture-how-aperture-works]: /docs/aperture/how-aperture-works

[docs-aperture-manage-spending]: /docs/aperture/manage-spending

[docs-aperture-mcp-server]: /docs/aperture/mcp-server

[docs-aperture-privacy]: /docs/aperture/privacy-and-data-retention

[docs-aperture-provider-compatibility]: /docs/aperture/reference/supported-providers-clients

[docs-aperture-retention]: /docs/aperture/configuration#database

[docs-tailnet]: /docs/concepts/tailnet
