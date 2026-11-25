---
title: "Install Tailscale on an Apple TV"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/appletv.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale on an Apple TV."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-appletv-2.md
---

# Install Tailscale on an Apple TV

> Source: https://tailscale.com/docs/install/appletv.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale on an Apple TV.

Last validated Jan 5, 2026

You can add your [Apple TV][xt-apple-appletv] to your Tailscale network (known as a tailnet) to access your media server content remotely, route your Apple TV traffic through an [exit node][docs-exit-nodes], or advertise your Apple TV as an exit node.

## Prerequisites

* Apple TV with tvOS version 17.0 or later. Version 18.0 or later is recommended.
* Verify that [Apple TV is configured as a home hub][xt-apple-docs-homehub].
* An [existing tailnet][docs-install] for connecting your Apple TV with your other devices.

## Install Tailscale on tvOS

1. Open tvOS on your Apple TV and select the App Store icon.

2. Search for the Tailscale app and select Get. You may be prompted to enter your Apple ID password to confirm.

3. Open the Tailscale app on tvOS. In the Welcome to Tailscale for tvOS page, select Install VPN Configuration, then select Allow.

4. In the Tailscale app interface, select Connect.

5. Use one of the following methods to authenticate the Apple TV to your tailnet:

   1. (Recommended) Scan the QR code for authorizing the Apple TV to your tailnet. Alternatively, you can type the URL into your device browser, such as a phone or a computer. You may be prompted to log in if your device needs to be authenticated to the tailnet.

   2. Using an iPhone or an iPad, go to the Tailscale admin console and [generate an auth key][docs-auth-keys-generate], then copy the auth key to your device. Using the [Apple TV Remote][xt-appletv-remote] app, select Use an auth key, paste the key, then select Log in.

> Note:
>
> If [device approval][docs-device-approval] is enabled, the Apple TV will not be accessible in the tailnet until an administrator approves the device.

Once connected to the tailnet, the Tailscale app on the Apple TV will display the app interface, available options, and device information. Also, note that your Apple TV will display in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

## Access remote media servers

If you have a media server such as [Plex][xt-apple-plex], [Channels][xt-getchannels], or [JellyFin][xt-jellyfin-docs] on an existing tailnet, you can access the content from your Apple TV. The following instructions assume that the Tailscale app is already installed and configured.

1. Open the Tailscale app on your Apple TV, and select My Other Devices.
2. Locate the media server name of the tailnet (for example, jellyfin).
3. Locate the tailnet DNS name. This can be found on the main page of the Tailscale app and in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console (for example, pangolin.ts.net).
4. Open the media server app on tvOS. When prompted for the media server address, enter the combined media server and tailnet DNS name (for example, jellyfin.pangolin.ts.net).

Additional configuration for the media server may be required. For more information about configuring media server apps on Apple TV, consult the documentation for the specific app you are using.

## Use a device exit node

You can route your Apple TV through a device exit node in your tailnet. This is useful if you would like your Apple TV to appear as if it is connected to the internet, from where the exit node is geographically located.

1. Open the Tailscale app on your Apple TV.
2. In the Exit Node section, select an exit node that you want to route traffic through.

When your Apple TV is using another device as an exit node, the active exit node connection will display in blue.
