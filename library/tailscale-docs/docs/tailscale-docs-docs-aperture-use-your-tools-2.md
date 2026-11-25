---
title: "Set up LLM clients: Kilo Code"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/use-your-tools.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Set up LLM clients: Kilo Code."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-use-your-tools.md
---

# Set up LLM clients

> Source: https://tailscale.com/docs/aperture/use-your-tools.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up LLM clients: Kilo Code.

## Kilo Code

Select Kilo Code on the Agents page. Save the generated configuration as kilo.jsonc in your home configuration directory or the project's root. Refer to the [Kilo Code custom model documentation][xt-kilo-models] for details. Reopen Kilo Code and select an Aperture model.

The gateway generates separate AI SDK provider blocks for compatible APIs and model families. Only configured models you can access appear. The generated configuration does not use ChatGPT subscription authentication.

## Grok Build

Select Grok on the Agents page. Save or merge the generated TOML into ~/.grok/config.toml. Start the client with grok, select a generated Aperture model, and send a test prompt. If Grok prompts for an xAI API key at startup, set XAI_API_KEY=not-needed for this launch. The generated per-model credentials take precedence for Aperture requests.

The generated configuration prefers OpenAI Chat Completions and uses Responses only for models without a Chat Completions route. The Grok Responses decoder has stricter response-shape requirements. If a response fails to decode, choose a model available through Chat Completions. This setup does not configure Anthropic Messages, native Google APIs, or Bedrock APIs.

## Other generated configurations

The Agents page also generates settings for Claude Code, Codex, OpenCode, GitHub Copilot CLI, Pi, and Hermes. Follow the instructions shown for the selected client. In particular:

* GitHub Copilot CLI uses environment variables in your shell profile, not a JSON configuration file.
* Pi uses ~/.pi/agent/models.json. The [CLI launcher][docs-cli-pi] uses a temporary extension instead.
* Hermes uses ~/.hermes/config.yaml. Merge the generated blocks into your existing file.

Gateway-generated configuration and CLI launchers can use different APIs for the same client, particularly OpenCode, Pi, and Hermes. Compare their back ends in the [client compatibility table][docs-client-compatibility].

\[Missing snippet: tailscale\_skill.mdx]

[ar-gateway-generated-configuration]: #gateway-generated-configuration

[docs-cli-pi]: /docs/aperture/cli#pi

[docs-cli]: /docs/aperture/cli

[docs-client-compatibility]: /docs/aperture/reference/supported-providers-clients#clients-and-agent-harnesses

[docs-get-started]: /docs/aperture/get-started

[docs-provider-compatibility]: /docs/aperture/reference/supported-providers-clients

[docs-set-up-providers]: /docs/aperture/set-up-providers

[docs-visible-agent-harnesses]: /docs/aperture/configuration#visible_agent_harnesses

[xt-grok]: https://docs.x.ai/build/overview

[xt-kilo-models]: https://kilo.ai/docs/code-with-ai/agents/custom-models

[xt-kilo]: https://kilo.ai/docs
