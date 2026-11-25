---
title: "Aperture CLI: Quick select not showing"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Quick select not showing."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-10.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Quick select not showing.

## Quick select not showing

If the main menu does not show the [0] quick select option even though you launched an agent before:

* The agent you last used was uninstalled.
* The provider you last used is no longer available from Aperture.
* The model you last used is no longer listed by the provider.
* The back end is no longer compatible with the provider.
* The endpoint used for the previous launch was removed or is no longer active.

The Aperture CLI only shows quick select when it can fully validate the previous launch state. Go through the normal selection flow to create a new launch record.

## Command-line reference

The Aperture CLI accepts the following flags:

| Flag        | Default | Description                                                                                                      |
| ----------- | ------- | ---------------------------------------------------------------------------------------------------------------- |
| -version  | false | Print version and exit                                                                                           |
| -debug    | false | Enable bridge diagnostics and display launch environment variables and arguments                                 |
| -endpoint | ""    | Open the specified Aperture URL instead of the saved endpoint. Uses APERTURE_ENDPOINT when the flag is omitted |
| -bridge   | ""    | Connect through the named bridge, creating it if needed. Uses APERTURE_BRIDGE when the flag is omitted         |

An explicit -endpoint or -bridge flag takes precedence over its environment variable, even when the flag value is empty.

If a bridge is specified without an endpoint URL, the Aperture CLI looks for Aperture at http://ai through that bridge. Specify both -bridge and -endpoint to use a different URL.

[ar-agent-binary-not-found]: #agent-binary-not-found

[ar-bridges]: #bridges

[ar-persistent-state]: #persistent-state

[ar-provider-type]: #select-a-provider-type

[ar-supported-agents]: #supported-agents

[co-download]: /download

[docs-aperture-configuration]: /docs/aperture/configuration

[docs-aperture-connectors]: /docs/aperture/connectors

[docs-aperture]: /docs/aperture

[docs-connect-outside-tailnet-ts-unplug]: /docs/aperture/connect-outside-tailnet#connect-using-ts-unplug

[docs-provider-compatibility]: /docs/aperture/reference/supported-providers-clients

[docs-set-up-providers]: /docs/aperture/set-up-providers

[docs-tailnet]: /docs/concepts/tailnet

[docs-troubleshooting]: /docs/aperture/troubleshooting

[docs-use-amazon-bedrock]: /docs/aperture/how-to/use-amazon-bedrock

## Command-line reference (cont. 1)

[docs-use-anthropic]: /docs/aperture/how-to/use-anthropic

[docs-use-claude-code]: /docs/aperture/how-to/use-claude-code

[docs-use-claude-desktop]: /docs/aperture/how-to/use-claude-desktop

[docs-use-codex]: /docs/aperture/how-to/use-codex

[docs-use-google-gemini]: /docs/aperture/how-to/use-google-gemini

[docs-use-openai]: /docs/aperture/how-to/use-openai

[docs-use-opencode]: /docs/aperture/how-to/use-opencode

[docs-use-geap]: /docs/aperture/how-to/use-gemini-enterprise-agent-platform

[docs-web-dashboard-admin]: /docs/aperture/reference/dashboard-admin

[xt-aperture-setup]: https://aperture.tailscale.com/

[xt-claude-code]: https://docs.anthropic.com/en/docs/claude-code

[xt-gemini-cli]: https://geminicli.com/

[xt-gh-aperture-cli]: https://github.com/tailscale/aperture-cli

[xt-github-copilot]: https://github.com/github/copilot-cli

[xt-go-install]: https://go.dev/doc/install

[xt-openai-codex]: https://github.com/openai/codex

[xt-opencode]: https://opencode.ai

[docs-gateway-setup]: /docs/aperture/use-your-tools#gateway-generated-configuration

[docs-use-openai-compatible-provider]: /docs/aperture/how-to/use-openai-compatible-provider
