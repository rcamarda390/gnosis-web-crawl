---
title: "Aperture CLI: Agent binary not found"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Agent binary not found."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-11.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Agent binary not found.

## Agent binary not found

If a coding agent doesn't appear in the main menu:

* Verify the agent binary is installed by running which <binary-name> (for example, which claude).
* Confirm the binary is in your $PATH, or in one of the directories the Aperture CLI checks: ~/.local/bin, ~/bin, ~/.npm-global/bin, or ~/.opencode/bin/ (OpenCode only). The additional directories checked vary by agent. Include system directories such as /usr/local/bin or /opt/homebrew/bin in your $PATH so all agents installed there can be found.
* Press i from the main menu to access install commands for each agent.

## No compatible provider types available

If a coding agent appears but offers no provider type options:

* Verify that your Aperture gateway has providers configured with the [API types the agent requires][docs-provider-compatibility].
* Check the Administration > Providers page of the [Aperture admin dashboard][docs-web-dashboard-admin] to confirm provider configuration.

## Agent exits immediately

If a coding agent launches but exits immediately:

* Run the Aperture CLI with the -debug flag to display the environment variables the Aperture CLI sets before launch:

  ```shell
  aperture -debug
  ```

* Check the agent's own logs for error messages.

* Verify the Aperture gateway forwards requests correctly for the selected provider type.

## Gemini CLI host validation fails

Gemini CLI 0.40 or later requires a custom gateway URL to use HTTPS and a fully qualified domain name (FQDN). If the Aperture CLI reports a host validation error when launching Gemini CLI:

* Confirm the Aperture endpoint uses https:// (not http://).
* Use your gateway's full tailnet name (for example, https://<aperture-hostname>.<tailnet-name>.ts.net) rather than a short hostname like ai.
* Update the endpoint in Settings > Aperture Endpoints.

The Aperture CLI's Gemini launcher rejects short hostnames and HTTP URLs. Other clients have their own URL requirements, such as Claude Desktop's HTTPS requirement.

## Conflicting environment variables in Claude Code settings

If the Aperture CLI reports conflicting environment variables when launching Claude Code:

* Open ~/.claude/settings.json and check the env section.

* Remove the variables listed in the error message. These can include:

  * ANTHROPIC_BASE_URL
  * ANTHROPIC_MODEL
  * ANTHROPIC_AUTH_TOKEN
  * ANTHROPIC_BEDROCK_BASE_URL
  * CLAUDE_CODE_USE_BEDROCK
  * CLAUDE_CODE_SKIP_BEDROCK_AUTH
  * CLOUD_ML_REGION
  * CLAUDE_CODE_USE_VERTEX
  * CLAUDE_CODE_SKIP_VERTEX_AUTH
  * ANTHROPIC_VERTEX_PROJECT_ID
  * ANTHROPIC_VERTEX_BASE_URL
  * ANTHROPIC_DEFAULT_OPUS_MODEL
  * ANTHROPIC_DEFAULT_SONNET_MODEL
  * ANTHROPIC_DEFAULT_HAIKU_MODEL
  * API_TIMEOUT_MS
  * ANTHROPIC_API_KEY

* The Aperture CLI sets these variables for you based on the selected provider type. This check is specific to Claude Code and its ~/.claude/settings.json file.

## Bridge fails to connect

If the Aperture CLI shows a connecting status for a bridge endpoint and then fails:

* First-time auth required: The first time a bridge connects, it needs to authenticate with Tailscale. The Aperture CLI opens the login URL in your browser and displays it at the bottom of the connection screen. If the browser does not open, press CTRL+Y to copy the URL and open it yourself.
* Bridge not authorized in your tailnet: Check that the bridge's node has been approved in your Tailscale admin console.
* Network issues: The bridge needs outbound internet access to connect to Tailscale.

## Bridge cannot be deleted

If pressing d on a bridge shows an error that the bridge is in use by an endpoint:

* Go to Settings > Aperture Endpoints and delete or reassign the endpoint that references this bridge first, then delete the bridge.
