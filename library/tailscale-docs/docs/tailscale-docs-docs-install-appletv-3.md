---
title: "Install Tailscale on an Apple TV: Test device latency"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/appletv.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale on an Apple TV: Test device latency."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-appletv.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-appletv-2.md
---

# Install Tailscale on an Apple TV

> Source: https://tailscale.com/docs/install/appletv.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale on an Apple TV: Test device latency.

## Test device latency

You can use the ping feature in the Tailscale app to test the latency (connectivity response time) between your Apple TV and other devices in your tailnet.

1. Open the Tailscale app on your Apple TV.
2. Select My Other Devices.
3. Select a device currently connected to your tailnet, and select it. This will automatically display a graph with the following information:

   * The name of the device you are pinging.
   * The device ping response time in milliseconds.
   * The device connection type. Typically, you'll first observe a connection that is relayed by way of a [DERP server][docs-derp-servers], then a switch to a direct connection to the device over the tailnet, which is the ideal [connection type][docs-connection-type].

## Troubleshooting

The most common reason an Apple TV cannot be accessed is because it has gone to sleep and is not configured as a home hub, which lets it remain connected to the network while in sleep mode. Typically, an Apple TV is automatically configured as a home hub during its initial setup. However, this feature can be disabled if:

* The Apple TV is moved to a different physical location.
* Significant configuration changes are made to the network.
* The version of tvOS is version 17. If you're still running tvOS 17, your home devices automatically choose a home hub depending on performance and device availability. This means that your Apple TV might not be automatically configured as a home hub. To check the version of tvOS is installed on an Apple TV, open the Settings app, select System > Software Updates and the version will display.

For more information, refer to the Apple topic [Set up your HomePod, HomePod mini, Apple TV, or iPad as a home hub][xt-apple-docs-homehub].

## Configure Apple TV as a home hub

To manually configure Apple TV as a home hub using tvOS version 18 and later:

1. Open tvOS on your Apple TV and go to Settings.
2. Verify that tvOS is authenticated to an iCloud account by selecting Users and Accounts, then select Default User, and verify the iCloud field contains account information.
3. From the Settings main menu, go to AirPlay and HomeKit, select the HomeKit field, and designate a room name for the Apple TV. This will automatically designate it as the home hub.

## Verify Apple TV as a home hub

There are multiple ways of verifying that an Apple TV is configured as a home hub.

* Put the Apple TV to sleep, then do one of the following:
  * In a tailnet device using iOS or Android, open the Tailscale app, tap the Apple TV in the device list, and then select the Ping option. A screen will display showing ping response information.
  * If the Apple TV is configured as an exit node use another device in your tailnet to verify that you can still connect to the Apple TV exit node.
* Open the Home app on an iOS device, go to Settings, select Home Hubs & Bridges, and look for the Apple TV.

If none of these options work, try restarting tvOS and verify again.

[docs-auth-keys-generate]: /docs/features/access-control/auth-keys#generate-an-auth-key

[docs-connection-type]: /docs/reference/connection-types

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-approval]: /docs/features/access-control/device-management/device-approval

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-install]: /docs/how-to/quickstart

[docs-mullvad-exit-nodes-use]: /docs/features/exit-nodes/mullvad-exit-nodes#use-mullvad-exit-nodes

[docs-subnets]: /docs/features/subnet-routers

[xt-apple-appletv]: https://www.apple.com/tv-home

[xt-apple-docs-homehub]: https://support.apple.com/HT207057

[xt-apple-plex]: https://apps.apple.com/app/plex-stream-live-tv-channels/id383457673

[xt-appletv-remote]: https://support.apple.com/108778

[xt-getchannels]: https://getchannels.com

[xt-jellyfin-docs]: https://jellyfin.org/docs
