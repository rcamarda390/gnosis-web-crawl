---
title: "Set up LLM clients"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/use-your-tools.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Set up LLM clients."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-use-your-tools-2.md
---

# Set up LLM clients

> Source: https://tailscale.com/docs/aperture/use-your-tools.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up LLM clients.

Last validated Nov 25, 2026

After [setting up Aperture][docs-get-started] and [configuring your providers][docs-set-up-providers], set up your LLM clients to route requests through your Aperture gateway.

Choose a setup method:

* Use the [Aperture CLI][docs-cli] to configure a client interactively.
* Copy [gateway-generated configuration][ar-gateway-generated-configuration] from the Agents page.
* Follow a client-specific guide below for manual setup and additional options.

Before choosing a client, compare its API requirements with your provider in [Supported providers and clients][docs-provider-compatibility].

## Client setup guides

[Aperture CLI](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md) — Use the Aperture CLI to discover, configure, and run coding agents that connect through your Aperture gateway.

[Set up the chat UI](https://tailscale.com/docs/aperture/how-to/set-up-chat-ui) — Configure models, curate the model picker, and manage access to the Aperture Chat interface.

[Use Claude Code with Aperture](https://tailscale.com/docs/aperture/how-to/use-claude-code) — Configure Claude Code to route requests through your Aperture gateway.

[Use Claude Code Action with Aperture](https://tailscale.com/docs/aperture/how-to/use-claude-code-action) — Configure the Claude Code GitHub Action to route requests through Aperture so CI runners authenticate with Tailscale identity instead of individual API keys.

[Use Claude Desktop with Aperture](https://tailscale.com/docs/aperture/how-to/use-claude-desktop) — Configure the Claude Desktop app to route Anthropic Messages model inference through your Aperture gateway.

[Use Codex with Aperture](https://tailscale.com/docs/aperture/how-to/use-codex) — Configure OpenAI Codex to route requests through your Aperture gateway.

[Use OpenCode with Aperture](https://tailscale.com/docs/aperture/how-to/use-opencode) — Configure OpenCode to route requests through your Aperture gateway.

[Use OpenAI-compatible tools with Aperture](https://tailscale.com/docs/aperture/how-to/use-openai-compatible-tools) — Configure Roo Code, Cline, and other clients that use OpenAI-compatible APIs to route requests through Aperture.

## Gateway-generated configuration

The Aperture gateway generates client settings from the models you have permission to use. Available clients and back ends depend on your gateway version, configured providers, and model grants.

Your administrator can also limit which clients appear on the Agents page and in the setup tour by using the [visible_agent_harnesses setting][docs-visible-agent-harnesses]. If a client you expect is missing, ask your administrator to check this setting and your model access. Hiding a client from the Agents page does not prevent you from installing it or accessing the gateway.

Before you begin, install the client you want to configure and connect your device to the gateway's tailnet. For [Kilo Code][xt-kilo] and [Grok Build][xt-grok], use the client's installation instructions.

1. Open your Aperture gateway in a browser and select Agents, or visit /agents on the gateway's host.
2. Select your client. Search for Kilo Code or Grok if its card is not initially visible. A client appears only when the gateway can generate a compatible configuration for it.
3. If the client offers multiple modes, select the API-key, subscription, or provider-specific mode that matches your setup.
4. Apply the settings shown on the page:
   * For file-based configuration, create the named file or merge the generated keys. Keep any unrelated settings.
   * For clients such as GitHub Copilot CLI, add the generated environment variables to your shell profile and reload it.
5. Follow the page's model-selection and launch instructions. Send a test prompt, then use the setup page's verification control to check that Aperture received the request.

The generated configuration is specific to your gateway and model access. Regenerate it when your provider configuration or model grants change. Use the client documentation linked from the setup page for platform-specific file locations.
