---
title: "Three ways to run Tailscale on macOS"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/macos-variants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Three ways to run Tailscale on macOS."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-macos-variants-2.md
---

# Three ways to run Tailscale on macOS

> Source: https://tailscale.com/docs/concepts/macos-variants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Three ways to run Tailscale on macOS.

Last validated Jan 5, 2026

> Note:
>
> The current version of the Tailscale client requires macOS Ventura 13.0 or later.

The best way to install Tailscale on macOS is to download and install our application from our package server.

[Download Tailscale](https://pkgs.tailscale.com/stable/Tailscale-latest-macos.pkg)

However, there are three ways (variants) to run Tailscale on macOS. You can choose the method that best fits your needs.

* Download and install our Standalone variant of the application directly [from Tailscale's package server][pk-stable-macos] (recommended).
* Install Tailscale from [the Mac App Store][xt-app-store-link].
* Download and install the open source tailscale + tailscaled CLI-only distribution from our [GitHub repository][xt-gh-tailscale-tailscaled-macos].

All three variants share the same core functionality for connecting your macOS device to Tailscale. However, there are subtle differences in the way that the variants are packaged and how they interact with macOS. You should choose the variant that best fits your use case.

We recommend downloading and installing the Standalone variant Tailscale app directly from our package server, as this variant offers more features, is not subject to limitations imposed on apps distributed through the App Store, and provides more control over the deployment of updates.

> Note:
>
> The following related video provides additional context and examples.

[Tailscale macOS Quickstart (video)](https://www.youtube.com/watch?v=vkZwu7I4tcY)

## Standalone variant

We always recommend installing the [Standalone variant][pk-stable-macos] of the Tailscale application on macOS.

In macOS Catalina 10.15, Apple added support for the [system extensions][xt-apple-system-extensions]
approach to implement VPNs. System extensions offer a more secure alternative to the legacy Kernel Extensions technology
previously used by many security and networking tools on older macOS versions. These extensions run with root privileges
but remain within a sandbox, ensuring that Tailscale operates isolated from the macOS kernel. A key advantage of system extensions
is their ability to be distributed outside of the Mac App Store. This lets us offer a version of Tailscale that doesn't require
an Apple ID for installation — you can open our .pkg installer to begin using Tailscale.

With the Standalone variant of our app, security updates are promptly distributed since they don't need to undergo Apple's App Store review process.
Additionally, Tailscale can detect third-party tools interfering with the VPN tunnel and notify you when conflicts are detected.

## Mac App Store variant

To be in the Mac App Store, applications are required by Apple to run in the [macOS App Sandbox][xt-apple-macos-sandbox],
isolating the app from the rest of the system. When running in a sandbox, VPN applications need to be a [Network Extension][xt-apple-network-extensions]
to implement VPNs or VPN-like functionality. The Network Extension system does not work for applications distributed outside of the Mac App
Store.

The main advantage of installing Tailscale through the Mac App Store is that it is very easy to get started. However, because both the Tailscale app and its Network Extension are sandboxed and running as the local user, there are a number of limitations.
For instance, a very common issue is that the Screen Time web filter can conflict with the Tailscale version distributed on the App Store.

## Open source tailscaled variant

It is possible to run the [open source Tailscale code (tailscaled)][xt-gh-tailscale-tailscaled-macos] on macOS.
This uses the kernel [utun interface][xt-wikipedia-tuntap],
rather than the Network Extension or System Extension frameworks. However, this variant does not include a graphical user interface (GUI); all functionality must be managed from the command line. Additionally when using the open source tailscaled variant, you won't be able to manage Tailscale from the VPN settings on macOS.

tailscaled on macOS is only recommended for unattended installs managed by
experienced macOS system administrators.
