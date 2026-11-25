---
title: "Tailscale Funnel: Serving the shared resource through the proxy"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-funnel.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Funnel: Serving the shared resource through the proxy."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel-3.md
---

# Tailscale Funnel

> Source: https://tailscale.com/docs/features/tailscale-funnel.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Funnel: Serving the shared resource through the proxy.

## Serving the shared resource through the proxy

After the local server on your device processes the request, it sends the response to the Tailscale server on your device. The Tailscale server then encrypts the response and sends it back to the Funnel relay server over the established TCP proxy.

Upon receiving the encrypted response, the Funnel relay server forwards it to the user's device. It does not decrypt its contents; it maintains the end-to-end encryption of the data. Finally, the user's device ends the TLS connection. It then decrypts the response and shows the requested information to the user accessing the Funnel URL.

## Get started with Funnel

Tailscale Funnel is disabled by default, but you can use the [Tailscale CLI][docs-cli] to enable the Funnel service and create Funnels.

## Requirements and limitations

Funnel requires the following to work:

* Tailscale v1.38.3 or later.
* [MagicDNS][docs-magicdns] enabled for your tailnet.
* [HTTPS][docs-enabling-https] enabled and valid HTTPS certificates for your tailnet.
* A funnel [node attribute][docs-node-attribute] in your tailnet policy file. This attribute tells Tailscale which tailnet users can use Funnel.

Additionally, Funnel has the following limitations:

* Funnel can only use DNS names in your [tailnet's domain][docs-tailnet-name] (tailnet-name.ts.net).
* Funnel can only listen on ports 443, 8443, and 10000.
* Funnel only works over [TLS][xt-wiki-tls]-encrypted connections.
* Traffic sent over a Funnel is subject to non-configurable bandwidth limits.
* Funnel only works on platforms that can run the Tailscale CLI.
* To use Funnel on macOS, you must use one of the [open source variants of the Tailscale application for macOS][docs-macos-variants].
* Serving a file, directory, or Unix socket requires root. Forwarding a port does not require root.
  * On Linux and on the [open source variant][docs-macos-variants] of the Tailscale client for macOS, run the command with sudo.
  * On Windows, run the command from an Administrator console.
* The same port number cannot be used for Serve (available only within the tailnet) and Funnel (available within the tailnet and to the public) at the same time.
  * If the most recent command to configure the port was serve, then the port will be completely private.
  * If the most recent command to configure the port was funnel, then the port will be completely public.

When you enable Funnel using the Tailscale CLI, Tailscale automatically creates valid HTTPS certificates and updates your tailnet policy file. By default, it lets any users in the autogroup:member [autogroup][docs-policy-syntax-autogroups] to use Funnel. You can adjust this by manually updating your tailnet policy file.

## Requirements and limitations (cont. 1)

> Warning:
>
> It is possible to frequently request a new certificate and exceed Let's Encrypt's rate limits. As a result, you may find yourself waiting 34 hours until you can try again. For more information, refer to Let's Encrypt's [rate limits documentation][xt-letsencrypt-rate-limits].

## Enable Funnel

Use the [tailscale funnel][docs-tailscale-funnel] command to enable Funnel. The command triggers a web interface that prompts you to approve enabling Funnel. After you approve it, Tailscale will create valid HTTPS certificates for your tailnet and add a funnel node attribute to your tailnet policy file.
