---
title: "Aperture CLI: If the connection fails"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: If the connection fails."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-3.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: If the connection fails.

## If the connection fails

When the Aperture CLI cannot reach your Aperture endpoint, it shows a setup guide instead of the main menu. For a direct endpoint, the setup guide checks your system Tailscale status:

| Status                                       | What to do                                                                                         |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Tailscale not installed                      | Install Tailscale from [tailscale.com/download][co-download].                                      |
| Tailscale not running                        | Start the Tailscale app or service on your machine.                                                |
| Tailscale not connected                      | Log in with tailscale up.                                                                        |
| Tailscale connected but Aperture unreachable | Set up Aperture at [aperture.tailscale.com][xt-aperture-setup], or enter a different Aperture URL. |

From the setup guide you can:

* Edit endpoint URL to point the Aperture CLI at a different Aperture gateway.
* Retry connection to try the current endpoint again.
* Connection options to manage your list of endpoints.

## Manage multiple endpoints

You can configure multiple Aperture gateway URLs and switch between them.

1. From the main menu, press s to open settings.

2. Select Aperture Endpoints.

3. Add or remove endpoints. To switch endpoints, select an endpoint and then Connect. The Aperture CLI uses it on the next startup after the connection succeeds.

To delete an endpoint, highlight it and press d. Connect to another endpoint before deleting the active one. Removing the last endpoint that uses a bridge also removes that bridge and prompts for confirmation if its device must be logged out of the tailnet.

## Launch a coding agent

After the Aperture CLI connects to Aperture, select a coding agent and provider type to start a coding session.

### Select an agent

The main menu lists coding agents detected on your device. Use the arrow keys and Enter to select an agent, or press its number key.

The [0] Quick select shortcut repeats your previous launch when its saved selections remain valid and its endpoint is still active. Press 0, or highlight the shortcut and press Enter, to relaunch it.

If an agent you expect is missing from the list, the Aperture CLI couldn't find its binary. Refer to the [troubleshooting section][ar-agent-binary-not-found] for resolution steps.

### Select a provider type

After selecting an agent, choose a provider type. This determines which API protocol the agent uses to reach models through the Aperture gateway. The CLI shows only [compatible provider types][docs-provider-compatibility].

### Automatic selection

When a provider, back-end, or model menu contains only one option, the Aperture CLI selects it automatically and proceeds to the next step. This behavior does not apply to the root menu, which lists all installed agents regardless of how many provider types each supports.

### What happens at launch

When you select an agent and provider type, the Aperture CLI:

1. Sets the environment variables the agent requires for the selected provider type. Some environment variable values include path suffixes (for example, /v1 or /bedrock) appended to the Aperture host URL.
2. Configures the agent to use Aperture.
3. Appends skip-permissions flags if you've enabled YOLO mode (full-auto mode).
4. Saves your selection as the last-used combination.
5. Hands the full terminal to the coding agent.

When the agent exits, the Aperture CLI re-checks the Aperture connection and returns to the main menu.

## Supported agents

The Aperture CLI lists only provider types that match both the agent and your Aperture configuration. Refer to [Supported providers and clients][docs-provider-compatibility] for provider and client API requirements.

The Aperture CLI calls the Gemini Enterprise Agent Platform provider type Google Vertex. Its menus and environment variables use this earlier name.
