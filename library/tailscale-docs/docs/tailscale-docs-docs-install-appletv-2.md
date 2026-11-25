---
title: "Install Tailscale on an Apple TV: Use a Mullvad exit node"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/appletv.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale on an Apple TV: Use a Mullvad exit node."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-appletv.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-appletv-3.md
---

# Install Tailscale on an Apple TV

> Source: https://tailscale.com/docs/install/appletv.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale on an Apple TV: Use a Mullvad exit node.

## Use a Mullvad exit node

> Note:
>
> This option is only available in the Tailscale app on tvOS if you've already purchased [Mullvad Exit Nodes][docs-mullvad-exit-nodes-use] for your tailnet.

You can route your Apple TV traffic through a Mullvad exit node in your tailnet. This lets you specify an exit node based on geographical location instead of choosing a tailnet device that is designated as an exit node.

1. Open the Tailscale app on your Apple TV.
2. Open the Exit Node section, then select Location Based Exit Nodes > Location Based.
3. Select the Mullvad exit node you want to use.

When your Apple TV is using a Mullvad exit node, the active exit node connection in the Tailscale app will display in blue.

## Advertise Apple TV as an exit node

You can use your Apple TV as an exit node, and configure other devices in your tailnet to route their traffic through Apple TV. This is useful if you would like to route traffic through your home internet connection when you're away.

1. Open the Tailscale app on your Apple TV.
2. Open the Exit Node section, and select None.
3. Select Run as Exit Node and confirm.
4. In your web browser, open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.
5. Locate the Apple TV in the list, select the  button, and select Edit route settings. Select the Use as exit node toggle to enable.

When your Apple TV is being used as an exit node:

* The active exit node connection will display in orange.
* The Apple TV device will display in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console with the Exit Node badge.

## Advertise Apple TV as a subnet router

Use these instructions if you want Apple TV to act as a [subnet router][docs-subnets] in your tailnet. This lets you remotely access resources on your home network that may not have Tailscale installed, such as a printer.

1. Open the Tailscale app on your Apple TV, and select Subnet Router.
2. Select Advertise New Route. A placeholder combined IP address and subnet mask (CIDR) of 192.168.1.0/24 will display. You can accept this default route, edit the route, and add multiple routes to advertise.

When adding or editing an advertised route, you must use the correct CIDR format, such as 192.168.1.0/24.

## Disconnect Apple TV from a tailnet

1. Open the Tailscale app on your Apple TV.
2. At the top of the screen, next to tailnet name, select Disconnect.

## Stop using another device as an exit node

Use these instruction to stop your Apple TV from using either a tailnet device exit node or a Mullvad location-based exit node.

1. Open the Tailscale app on your Apple TV.
2. In the Exit Node section, select Disable next to the exit node currently in use.

The exit node that you stopped using will continue to display at the top of the screen as Disabled. If you no longer want it to be displayed there, select None, and the exit node will move back down to the Exit Nodes In My Tailnet section.

## Stop using Apple TV as an exit node

Use these instructions if you want to stop using Apple TV as an exit node in your tailnet.

1. Open the Tailscale app on your Apple TV.
2. In the Exit Node section, select your Apple TV in the list to turn off exit node usage for the device entirely, or select another exit node to use instead.
   * If you select the Apple TV and no longer want to use an exit node for the device, select Disable.
   * If you select another exit node to use instead of the Apple TV, select Stop using as exit node.
