---
title: "Secure your internet traffic on public Wi-Fi using an Apple TV"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/secure-traffic-public-wifi-appletv.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Secure your internet traffic on public Wi-Fi using an Apple TV."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-secure-traffic-public-wifi-appletv-2.md
---

# Secure your internet traffic on public Wi-Fi using an Apple TV

> Source: https://tailscale.com/docs/solutions/secure-traffic-public-wifi-appletv.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure your internet traffic on public Wi-Fi using an Apple TV.

Last validated Dec 15, 2025

When you connect to public Wi-Fi in places like hotels, airports, or cafés, your internet activity gets exposed to others on the same public network. This exposure can put your privacy at risk when you check email, log in to bank accounts, use cloud services, or engage in any other activity involving your personal information.

By routing your internet traffic through your Apple TV, you protect that activity. Your device creates a secure, encrypted connection to your Apple TV, which then sends your traffic to the internet using your home network. This process keeps your browsing private, even while you use unfamiliar or unsecured networks. We also refer to this type of traffic routing as an [exit node][docs-exit-nodes].

In addition to improving privacy, routing traffic through your Apple TV can help with location-based access. Some websites and streaming platforms only allow connections from your home country or region. By sending traffic through the Apple TV, those services identify it as coming from your home network, which can allow access to region-locked content.

The benefits of routing your Tailscale network (known as a tailnet) traffic using an Apple TV include:

* Use a device you may already own. No need for extra hardware or network configuration.
* Apple TVs are typically always on and connected to your home internet, making them a reliable option for routing traffic when you're away.
* Tailscale is free with the Personal plan that supports up to 6 users, unlimited user devices, and 50 tagged devices.
* The Tailscale app for Apple TV is free and available in the Apple App Store.

## Prerequisites

To follow this guide, you need:

* A device such as a phone or laptop to log in and create the tailnet. Tailscale runs on most operating systems, including Linux, Windows, macOS, iOS, and Android.
* An email account that uses a [single sign-on (SSO) identity provider][docs-sso-providers], such as Apple, Google, or Microsoft.
* An Apple TV HD or Apple TV 4K running tvOS version 17 or later.

## Step 1: Create your tailnet

To create your own tailnet, [download][co-download] and install the client on a device such as a phone or laptop, and log in using your existing identity provider. Choose the Personal option and follow the remaining instructions to complete the process. Your personal tailnet is now configured and ready to use.

Choosing use case for tailnet creation.

Now go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, confirming it's connected to your tailnet. The admin console is where you can manage the users, devices, and permissions for your tailnet.

Choosing use case for tailnet creation.

Next you'll configure Tailscale on your Apple TV.
