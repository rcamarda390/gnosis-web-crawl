---
title: "Secure your internet traffic on public Wi-Fi using an Apple TV: Step 3: Configure devices to use Apple TV for traffic ro"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/secure-traffic-public-wifi-appletv.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Secure your internet traffic on public Wi-Fi using an Apple TV: Step 3: Configure devices to use Apple TV for traffic ro."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-secure-traffic-public-wifi-appletv.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-secure-traffic-public-wifi-appletv-2.md
---

# Secure your internet traffic on public Wi-Fi using an Apple TV

> Source: https://tailscale.com/docs/solutions/secure-traffic-public-wifi-appletv.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure your internet traffic on public Wi-Fi using an Apple TV: Step 3: Configure devices to use Apple TV for traffic ro.

## Step 3: Configure devices to use Apple TV for traffic routing (cont. 1)

You can use an exit node from the menu bar. Open the Tailscale menu and select Exit Nodes. (If you are running a Tailscale client version earlier than v1.60.0, the menu string to select is Use exit node.) Then, select the machine name of the exit node to use.

To [allow direct access to your local network][docs-exit-node-local-network-access] when routing traffic through an exit node, select Allow Local Network Access.

#### tvOS

To allow your Apple TV to use another device in your tailnet as an exit node, refer to [Install Tailscale on an Apple TV][docs-appletv-use-exit-node].

#### Windows

You can use an exit node from the system tray menu. Select the Tailscale icon and select Use exit node. Then, select the machine name of the exit node to use.

If you want to [allow direct access to your local network][docs-exit-node-local-network-access] when routing traffic through an exit node, select Allow local network access.

Now the device's internet traffic will be securely routed through the Apple TV's network connection.

## Conclusion

In this guide, you configured your Apple TV as a secure routing point for your tailnet. This setup gives you an always-available way to protect your network traffic, whether you're on public Wi-Fi, traveling, or working remotely. By sending traffic through your home network, you maintain a trusted connection and can access region-specific content.

## Further exploration

* [Add additional devices][docs-device-add] to your tailnet.
* [Invite other users][docs-invite-any-user] to your tailnet to let them route their device traffic.
* Configure [VPN On Demand][docs-vpn-on-demand] on iOS and macOS devices to automatically enable traffic routing to your Apple TV when you leave your home.
* Configure [shortcuts][docs-shortcuts] on iOS and macOS devices to enable or disable routing through your Apple TV.
* Configure your Apple TV as a [subnet router][docs-appletv-subnet] to let you remotely access home network devices that don't have Tailscale installed, such as printers or smart home devices.
* Refer to [Install Tailscale on an Apple TV][docs-apple-tv] for more information and troubleshooting tips.

[co-download]: /download

[docs-apple-tv]: /docs/install/appletv

[docs-appletv-subnet]: /docs/install/appletv#advertise-apple-tv-as-a-subnet-router

[docs-appletv-use-exit-node]: /docs/install/appletv#use-a-device-exit-node

[docs-device-add]: /docs/features/access-control/device-management/how-to/set-up

[docs-exit-node-local-network-access]: /docs/features/exit-nodes/use#local-network-access

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-invite-any-user]: /docs/features/sharing/how-to/invite-any-user

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-shortcuts]: /docs/features/mac-ios-shortcuts#exit-nodes

[docs-sso-providers]: /docs/integrations/identity

[docs-tailscale-ip-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-vpn-on-demand]: /docs/features/client/ios-vpn-on-demand
