---
title: "Tailscale Serve: Identity headers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-serve.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Serve: Identity headers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-serve.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-serve-3.md
---

# Tailscale Serve

> Source: https://tailscale.com/docs/features/tailscale-serve.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Serve: Identity headers.

## Identity headers

> Note:
>
> Serve traffic includes identity headers when serving traffic from your tailnet using Tailscale Serve. Funnel traffic, which is publicly available, does not include identity headers.

When you use Serve to proxy traffic to a local service running on your device, it adds a few [Tailscale identity][docs-tailscale-identity] headers to the request sent to your backend. The destination server can use these headers to identify the Tailscale user associated with the request. If Serve finds the following headers on an incoming request, it will remove them for security reasons, to avoid header spoofing.

* Tailscale-User-Login: Filled with the requester's login name (for example, alice@example.com).
* Tailscale-User-Name: Filled with the requester's display name (for example, Alice Architect).
* Tailscale-User-Profile-Pic: Filled with the requester's profile picture URL, if their identity provider provides one (for example, https://example.com/photo.jpg).

If the values contain non-ASCII values, Tailscale might use [RFC2047][xt-rfc-2047] "Q" encoding (for example, =?utf-8?q?Ferris_B=C3=BCller?=).

> Note:
>
> These identity headers are not populated for traffic originating from [tagged devices][docs-tags].

You can use the identity headers with a custom backend or third-party services that offer authentication proxy authentication, such as [Grafana][xt-grafana-config-auth-proxy].

Although identity headers are only populated for tailnet traffic, this includes traffic from external users who have accepted a share of your device. For example, if you share a device with a friend and have it configured with a Serve proxy, Tailscale populates the identity headers when your friend visits the Serve URL.

## Identity headers (cont. 1)

> Tip:
>
> When you use the identity headers to authenticate to a backend service, it's best practice to only have the service listen on localhost. Otherwise, any user that can call your service directly (rather than with the Serve URL) could trivially provide their own values for these HTTP headers. By listening only on localhost, this limits tampering to only other services running on the Serve device, and not anyone on your LAN or tailnet.

## App capabilities header

> Note:
>
> Serve traffic can be configured to forward a header with selected app capabilities of the connected user or tagged device. Similar to identity headers, this isn't available for Funnel traffic, which is publicly available.
>
> This feature is available in Tailscale v1.92 or later.

When you use Serve to proxy traffic to a local service running on your device, you can use the --accept-app-caps command line flag to specify which [app capabilities][docs-app-capabilities] of a user or tagged node Serve should forward.
If a user or tagged node that makes a request has been granted any of the app capabilities specified, Serve will convert them into serialised JSON and forward them in a header called Tailscale-App-Capabilities.
For an example of what this can look like, refer to the [Tailscale Serve examples][docs-serve-examples-app-caps].

Tailscale uses [RFC2047][xt-rfc-2047] "Q" encoding for values that contain non-ASCII characters (for example, =?utf-8?q?{"example.com/cap/monitoring":[{"role":"=F0=9F=90=BF=EF=B8=8F"}]}?=).

If Serve finds the Tailscale-App-Capabilities header on an incoming request, Serve will remove it for security reasons, just like any Tailscale identity headers, to avoid header spoofing.

> Tip:
>
> When you use the capability headers to authorize users or tagged nodes at a backend service, it's best practice to only have the service listen on localhost. Otherwise, any user that can call your service directly (rather than with the Serve URL) could trivially provide their own values for these HTTP headers. By listening only on localhost, this limits tampering to only other services running on the Serve machine, and not anyone on your LAN or tailnet.
