---
title: "Aperture CLI: OpenCode"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: OpenCode."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-6.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: OpenCode.

## OpenCode

[OpenCode][xt-opencode] is a terminal coding agent that supports multiple AI providers. For setup instructions, refer to [use OpenCode with Aperture][docs-use-opencode].

* Binary: opencode
* Install: curl -fsSL https://opencode.ai/install | bash

The Aperture CLI configures OpenCode to route requests through Aperture for the duration of the session.

The Aperture CLI picks one of six AI SDK back ends automatically based on the provider's compatibility map:

| Provider API            | AI SDK package              |
| ----------------------- | --------------------------- |
| OpenAI Responses        | @ai-sdk/openai            |
| Anthropic Messages      | @ai-sdk/anthropic         |
| OpenAI Chat             | @ai-sdk/openai-compatible |
| Google Vertex (Gemini)  | @ai-sdk/google-vertex     |
| Amazon Bedrock Converse | @ai-sdk/amazon-bedrock    |
| Google Gemini           | @ai-sdk/google            |

For Amazon Bedrock providers, the Aperture CLI also sets placeholder environment variables (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and AWS_REGION) since Aperture handles authentication upstream.

The CLI has two limitations for OpenCode:

* Bedrock: The back end uses the Converse SDK even if a provider advertises only InvokeModel. Enable bedrock_converse and select a model that supports Converse.
* Google Vertex: The back end uses the Google publisher path. Select a Gemini model, not Google-hosted Anthropic.

The [gateway-generated configuration][docs-gateway-setup] also has model-aware back ends for Claude InvokeModel and Google-hosted Anthropic.

The Aperture CLI does not pass a full-auto mode flag to OpenCode. Select models inside OpenCode.

## OpenAI Codex

[OpenAI Codex][xt-openai-codex] is OpenAI's terminal coding agent. For setup instructions, refer to [use Codex with Aperture][docs-use-codex].

* Binary: codex
* Provider types: [OpenAI Responses][docs-use-openai]
* Install: curl -fsSL https://chatgpt.com/codex/install.sh | CODEX_NON_INTERACTIVE=1 sh on macOS and Linux, or npm install -g @openai/codex on Windows
* Full-auto flag: --dangerously-bypass-approvals-and-sandbox

The Aperture CLI configures Codex for each launch without replacing CODEX_HOME or rewriting your existing Codex configuration:

* Passes --config overrides that select the tailscale_aperture_cli provider and set its base_url to the Aperture host with /v1 appended.
* Sets APERTURE_CODEX_API_KEY to "not-needed" in the Codex process environment and configures the provider to read that variable.
* Passes your selected model with --model.
* When it prepares a temporary model catalog, passes its path with --config model_catalog_json=... and removes the catalog after Codex exits.

## Claude Cowork

The Aperture CLI lists [Claude Desktop][docs-use-claude-desktop] as Claude Cowork. This setup configures the desktop app's Anthropic Messages inference connection, not every desktop feature. Unlike the CLI agents above, it has no binary in $PATH, no environment variables, and no full-auto mode flag.

* Platform availability: macOS, Windows (not available on Linux)
* Install: The Aperture CLI opens the Claude download page in your browser. Install the app, then return to the Aperture CLI.
* Configuration: The Aperture CLI configures Claude Desktop to use the Aperture gateway.
  * On macOS, this uses defaults write to set the com.anthropic.claude domain.
  * On Windows, this writes to the HKCU\SOFTWARE\Policies\Claude registry key.
  * The Aperture CLI writes three settings: inferenceProvider=gateway, inferenceGatewayApiKey=-, and inferenceGatewayBaseUrl={url}.
* HTTPS requirement: Claude Desktop requires HTTPS for the gateway URL. The Aperture CLI automatically converts HTTP URLs to HTTPS. The URL must present a certificate your operating system trusts.
* No provider selection: This connection uses the Aperture gateway's Anthropic Messages endpoint, not native Bedrock InvokeModel or Converse. The Aperture CLI does not offer back-end or model selection. Select models inside Claude Desktop.
