---
title: "Tailscale Funnel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-funnel.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Funnel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel-2.md
---

# Tailscale Funnel

> Source: https://tailscale.com/docs/features/tailscale-funnel.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Funnel.

Last validated Jan 20, 2026

> Note: Tailscale Funnel is currently in beta.

> Note: Tailscale Funnel is available for [all plans](https://tailscale.com/pricing).

Tailscale Funnel lets you route traffic from the broader internet to a local service running on a device in your Tailscale network (known as a tailnet). You can use it to share a local service, like a web app, for anyone to access—even if they don't use Tailscale.

> Tip:
>
> If you'd like to share local services only with other devices in your tailnet, use [Tailscale Serve][docs-serve] instead. Also check out [Funnel vs. sharing][docs-funnel-vs-sharing].

> Note:
>
> The following related video provides additional context and examples.

[Serve and Funnel | Tailscale Explained (video)](https://www.youtube.com/watch?v=MpxmfpCl20c)

Explore the following topics to find more information about Tailscale Funnel:

* [Get started with Funnel][ar-get-started]
* [How Funnel works][ar-how-funnel-works]
* [The tailscale funnel command][docs-tailscale-funnel]
* [Troubleshoot Funnel][ar-troubleshoot-funnel]
* [Funnel examples][docs-funnel-examples]

## How Funnel works

Funnel exposes a local resource to the internet through a unique Funnel URL. Using Funnel to share a local resource creates an encrypted tunnel from the internet to a specific resource on your device. Tailscale does this using a TCP proxy and Funnel relay servers.

Diagram showing how Tailscale Funnel works

When you share a local resource with Funnel, it creates a unique Funnel URL that you can share. When someone uses your Funnel URL, their device sends a request to the Funnel relay server. After receiving the request, the Funnel relay server will establish a TCP proxy to your device using Tailscale. This proxy is an encrypted tunnel between the local resource and the device accessing the Funnel URL that points to it. Using a TCP proxy protects the shared data and lets Tailscale hide the IP address of your local device. The Funnel relay server cannot decrypt data sent over this proxy.

Where to go next

The process, from creating a Funnel to accessing a resource shared through it, involves:

* [Creating and sharing the Funnel URL][ar-creating-funnel].
* [Resolving the Funnel URL to an IP address][ar-resolving-funnel-url].
* [Establishing an encrypted proxy][ar-establishing-encrypted-proxy].
* [Serving the shared resource through the proxy][ar-serving-shared-resource].

## Creating and sharing the Funnel URL

When you share a local resource with Funnel, it creates a unique Funnel URL that you can share. The generated URL points only to the specific resource you used Funnel to share. So, if you share a local web server, the Funnel only shares that specific web server. Likewise, if you share a file or directory, the Funnel only shares the specific file or directory.

## Resolving the Funnel URL to an IP address

When a device tries to access a Funnel URL, it first contacts public DNS servers to resolve the URL to an IP address. These DNS servers respond with the IP address of a Funnel relay server, not your device's IP address. This step hides your device's location from the public internet. After resolving the URL to an IP address, the device sends a request to the Funnel relay server.

## Establishing an encrypted proxy

After receiving the request, the Funnel relay server creates a TCP proxy to your device over Tailscale. This proxy acts as an encrypted relay between the Funnel relay server and your device. It ensures that your device's IP address is never exposed to the internet.

Funnel relay servers do not decrypt the traffic between public devices and your device. This ensures that Tailscale cannot access or read any content. It maintains end-to-end [encryption][docs-encryption] and privacy.

The Tailscale server running on your device receives the encrypted request from the TCP proxy. It then terminates the [TLS][xt-wiki-tls] connection and passes the decrypted request to the local service you exposed through Funnel. The local service processes the request and generates a response.
