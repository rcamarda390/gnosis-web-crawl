---
title: "Aperture CLI: Assign a bridge to an endpoint"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Assign a bridge to an endpoint."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-8.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Assign a bridge to an endpoint.

## Assign a bridge to an endpoint

After creating a bridge, connect it to an Aperture endpoint:

1. Go to Settings > Aperture Endpoints.
2. Press a to add a new endpoint.
3. Select Bridge (instead of Direct).
4. Choose the bridge to use. The Aperture CLI starts connecting through it to http://ai.
5. If your gateway uses a different URL, type it on the connection screen and press Enter. If the default URL has already connected, return to Aperture Endpoints, select the connection, and select Change URL.

After a successful connection to a custom URL, the endpoint appears in your endpoint list with a label such as https://ai.example.com via work.

## Activate a bridge endpoint

To reconnect to a saved bridge endpoint, select it from the Aperture Endpoints list, then select Connect or Reconnect. The Aperture CLI:

1. Shows a connecting status: Connecting bridge work to https://ai.example.com ...
2. Displays bridge connection logs as they arrive.
3. Runs the preflight check against the local proxy once connected.
4. Shows the main menu on success.

The first activation for a new bridge requires Tailscale authentication. The Aperture CLI opens the login URL in your browser and displays it at the bottom of the connection screen. Follow that URL to authorize the node in your [tailnet][docs-tailnet]. Press CTRL+Y to copy the URL if you need to open it yourself.

## Delete a bridge

1. Go to Settings > Bridges.
2. Use the arrow keys to highlight the bridge to remove.
3. Press d to remove it. If the bridge has joined a tailnet, review the confirmation and press y to log its device out and discard the saved login.

You cannot delete a bridge from this menu while an endpoint still uses it. Remove the corresponding connection from Aperture Endpoints instead. Removing the last connection through a bridge also removes the bridge.

## Connection types

| Endpoint type | Requires Tailscale daemon | How it connects                                                                 |
| ------------- | ------------------------- | ------------------------------------------------------------------------------- |
| Direct        | Yes                       | The agent connects to the Aperture URL through the system Tailscale connection. |
| Bridge        | No                        | The agent connects to the Aperture URL through a bridge.                        |

## Configure settings

Press s from the main menu to open the settings screen.

## Manage bridges

Add and remove bridges for connecting to Aperture without the system Tailscale daemon. For details on when to use them, refer to [bridges][ar-bridges].

1. Select Bridges from the settings menu.
2. Press a to add a new bridge and enter a name.
3. To delete an unused bridge, highlight it and press d. Confirm the logout if prompted.

## Manage Aperture endpoints

Add and remove Aperture gateway URLs. The active endpoint is the host the Aperture CLI connects to on startup.

1. Select Aperture Endpoints from the settings menu.
2. Press a to add a new endpoint. Choose Direct to enter a URL directly, or Bridge to connect without the system Tailscale daemon.
3. To switch to a different endpoint, select it from the list, then select Connect.
4. To delete an endpoint, highlight it and press d. You must connect to another endpoint before removing the active one. Removing the last connection through a bridge also removes the bridge, with confirmation if its device must be logged out.
