---
title: "Aperture CLI: Keyboard shortcuts"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Keyboard shortcuts."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-10.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Keyboard shortcuts.

## Keyboard shortcuts

The following keyboard shortcuts are available in the Aperture CLI:

| Key                       | Action                                                   |
| ------------------------- | -------------------------------------------------------- |
| Up/Down or j/k    | Move cursor                                              |
| Left/Right or h/l | Move between columns (in two-column layout)              |
| Enter or number key     | Select item                                              |
| s                       | Open settings (from the main menu)                       |
| i                       | Install agents (from the main menu)                      |
| a                       | Add an endpoint or bridge (in the corresponding menu)    |
| d                       | Delete an endpoint or bridge (in the corresponding menu) |
| y/n                   | Confirm or cancel (in confirmation prompts)              |
| Esc                     | Go back                                                  |
| q                       | Quit from the main menu, or go back from a sub-menu      |
| CTRL+C                  | Quit from any screen                                     |
| CTRL+Y                  | Copy the bridge login URL while it is displayed          |

## Persistent state

The Aperture CLI stores settings and state in the OS default configuration directory under aperture/:

* macOS: ~/Library/Application Support/aperture/
* Linux: $XDG_CONFIG_HOME/aperture/ if set, otherwise ~/.config/aperture/
* Windows: %APPDATA%\aperture\

| File or directory   | Purpose                                                                    |
| ------------------- | -------------------------------------------------------------------------- |
| settings.json     | Aperture endpoint URLs, bridges, and YOLO mode preference                  |
| launcher.json     | Last-used agent, provider type, provider ID, and model selection           |
| bridges/<suffix>/ | Tailscale state for each bridge, with bridge- removed from the bridge ID |
| gemini-home/      | Managed Gemini configuration, including .gemini/settings.json            |

The Aperture CLI creates these files automatically on first use.

The settings.json file stores endpoints (with optional bridgeId references), bridge definitions, and the YOLO mode setting:

```json
{
  "bridges": [
    {
      "id": "bridge-a1b2c3",
      "name": "work"
    }
  ],
  "endpoints": [
    {
      "url": "https://ai.example.com"
    },
    {
      "url": "https://ai-staging.example.com",
      "bridgeId": "bridge-a1b2c3"
    }
  ],
  "yoloMode": false
}
```

## Limitations

The Aperture CLI has the following limitations:

* Installation requires Go: Installing the Aperture CLI with go install or building it from source requires Go v1.26.6 or later.
* Terminal-based interface only: The Aperture CLI runs in the terminal. There is no graphical interface.
* No concurrent agents: You can run one coding agent at a time per Aperture CLI session. To run multiple agents simultaneously, open separate terminal sessions.
* Claude Cowork not available on Linux: The Claude Cowork desktop agent is available on macOS and Windows only.
* No connector management: Manage connectors and MCP gateway settings in Administration > Connectors in the [admin dashboard][docs-web-dashboard-admin] or in the [JSON configuration][docs-aperture-configuration]. Refer to [Connectors][docs-aperture-connectors] for setup instructions.

## Troubleshoot the Aperture CLI

If the Aperture CLI doesn't behave as expected, check the following common issues. For general Aperture issues, refer to [troubleshooting Aperture][docs-troubleshooting].

## Aperture host unreachable

If the Aperture CLI can't connect to the Aperture host during the preflight check:

* Verify that your device can reach the Aperture gateway.
* Confirm the host URL is correct.
* Check your network connection, firewall rules, and tailnet policy file rules.

Select Edit endpoint URL in the setup guide to try a different URL.
