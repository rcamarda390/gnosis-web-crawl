---
title: "Secure your internet traffic on public Wi-Fi using an Apple TV: Step 2: Install and configure Tailscale on your Apple TV"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/secure-traffic-public-wifi-appletv.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Secure your internet traffic on public Wi-Fi using an Apple TV: Step 2: Install and configure Tailscale on your Apple TV."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-secure-traffic-public-wifi-appletv.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-secure-traffic-public-wifi-appletv-3.md
---

# Secure your internet traffic on public Wi-Fi using an Apple TV

> Source: https://tailscale.com/docs/solutions/secure-traffic-public-wifi-appletv.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure your internet traffic on public Wi-Fi using an Apple TV: Step 2: Install and configure Tailscale on your Apple TV.

## Step 2: Install and configure Tailscale on your Apple TV to route traffic

To install Tailscale on your Apple TV, open the App Store, search for the Tailscale app, and download it. Once installed, open the app, follow the prompts, and grant any requested permissions.

Launch the app and select Connect to add the Apple TV to your tailnet. A QR code will appear on screen. You can scan it with your phone or enter the provided URL into a browser on another device. This step signs you in and authorizes the Apple TV to join your tailnet. To confirm the connection, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and look for the Apple TV in the device list.

Now open the Tailscale app on the Apple TV and go to the Exit Node section. Select Run as Exit Node. Then, in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, find the Apple TV in the list, select the  button, choose Edit route settings, and toggle Use as exit node to enable it. Other devices in your tailnet can now route their traffic through your Apple TV.

Devices in a tailnet periodically re-authenticate to stay secure through device key expiry, which requires re-authentication after a set period. For devices that should remain continuously connected, such as servers, Raspberry Pis, media centers, smart home hubs, Docker hosts, and NAS devices, you can disable key expiry to avoid any unnecessary disruptions.

To disable key expiry for a device, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, select the  icon next to the device, then select Disable key expiry.

> Warning:
>
> Disabling key expiry reduces security and can expose your network if the device or key is compromised. Only do this for trusted devices and revoke the key immediately if the device is lost or replaced. For more information, refer to [Key expiry][docs-key-expiry].

Next you'll configure devices to use the Apple TV to route traffic.

## Step 3: Configure devices to use Apple TV for traffic routing

To configure a device to route its traffic through your Apple TV, open the Tailscale app on a device, go to the Exit Nodes section, and select the Apple TV. The instructions for enabling an exit node vary depending on the device's operating system.

#### Android

1. Open the Tailscale app on the Android device and go to the Exit Node section.
2. Select the exit node that you want to use. If you want to [allow direct access to your local network][docs-exit-node-local-network-access] when routing traffic through an exit node, toggle Allow LAN access on.
3. On the app home screen, confirm that the selected device displays in the Exit Node section. When an exit node is being used for the device, the section will turn blue.

To stop a device from using an exit node, go to the Exit Node section and select None.

#### iOS

You can use an exit node from the top of the screen.

Select the exit node that you want to use. To stop using an exit node, disable the one you currently use or select None from the Exit Node list.

#### Linux

Run tailscale set with the --exit-node= flag, passing the [Tailscale IP address][docs-tailscale-ip-addresses] of the exit node.

```shell
sudo tailscale set --exit-node=<exit-node-ip>
```

You can find the IP address for the device from the admin console or by running tailscale status.

Alternatively, set --exit-node-allow-lan-access to true to [allow direct access to your local network][docs-exit-node-local-network-access] when routing traffic through an exit node.

```shell
sudo tailscale set --exit-node=<exit-node-ip> --exit-node-allow-lan-access=true
```

To stop using an exit node, run the --exit-node flag without passing in an IP address.

```shell
sudo tailscale set --exit-node=
```

#### macOS
