---
title: "Funnel vs. sharing devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/funnel-vs-sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Funnel vs. sharing devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-funnel-vs-sharing-2.md
---

# Funnel vs. sharing devices

> Source: https://tailscale.com/docs/reference/funnel-vs-sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Funnel vs. sharing devices.

Last validated Aug 3, 2025

Tailscale offers more than one way to serve and share resources. You can use [Tailscale Funnel][docs-funnel] to share resources outside your Tailscale network (known as a [tailnet][docs-tailnet]) or use [device sharing][docs-sharing] to share an entire device with someone. The following table lists the differences between these features and describes when each works best.

|                      | Funnel                                                | Sharing a device                                         |
| :------------------- | :-------------------------------------------------------- | :----------------------------------------------------------- |
| Purpose          | Expose local services to the public internet.             | Share specific devices with a single person.                 |
| Access           | Anyone with the Funnel URL can access the shared service. | The specific person you shared the device with.              |
| Use case example | Sharing a local web server with a contract employee.      | Giving someone temporary access to a device in your tailnet. |

Although both Funnel and device sharing serve similar purposes: to share with someone outside of your tailnet, their use cases and functionality differ.

## Funnel

Funnel is for more ephemeral purposes where you might quickly share a link with someone. It doesn't work with other Tailscale features like [subnet routers][docs-subnets], [exit nodes][docs-exit-nodes], or [access controls][docs-access-control].

Funnel works best for sharing a single resource, such as a service or a folder, temporarily. You can share the resource using a unique Funnel URL. The person you share the URL with can only access the resource when their device is online, the service is running, and Funnel is running.

Use Funnel to:

* Temporarily share a service running on your device with anyone on the public internet.
* Temporarily share a file or a folder on your device with anyone on the public internet.

Consider using device sharing instead if:

* You need to share with only a specific person.
* You want the person to retain access to the device until you unshare the device.
* You want to apply access control policies to the person you're sharing with.
* You want to share more than a single service.

[Tailscale Funnel](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel.md) — Securely route internet traffic to local services using Tailscale Funnel.

## Sharing a device

Sharing a device is more temporary than [inviting someone to your tailnet][docs-invite-users] (which increases your user count), but less temporary than sharing a single resource with Funnel.

Sharing a device works best for sharing an entire device with someone outside your tailnet. When you share a device, you send an invite link to the person you want to share with. Tailscale automatically [quarantines][docs-sharing-quarantine] devices you share. This means the shared device can only respond to inbound connections; it cannot use outbound connections. You can further refine their access with [access control policies][docs-access-control] for shared devices. For example, you can apply an access control policy to the user's email address so that they can only access port 22 on devices tagged with tag:shared.

Use device sharing to share a single device with a specific person in a quarantined way that you can further manage using access control policies.

Consider using Funnel instead if you only need to share a single service for a short period of time.

[Share your machines with other users](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing.md) — Give a Tailscale user on another tailnet access to a private machine within your tailnet, without exposing the machine publicly.
