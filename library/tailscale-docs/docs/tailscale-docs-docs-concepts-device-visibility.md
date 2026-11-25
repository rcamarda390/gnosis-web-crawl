---
title: "What devices can connect to or know mine?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/device-visibility.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What devices can connect to or know mine?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-device-visibility-2.md
---

# What devices can connect to or know mine?

> Source: https://tailscale.com/docs/concepts/device-visibility.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What devices can connect to or know mine?.

Last validated Jan 5, 2026

This topic explains how Tailscale manages device visibility and connections between devices in your Tailscale network (known as a [tailnet][docs-tailnet]). Understanding these concepts helps you control which devices can connect to each other and what resources they can access.

## Device visibility in Tailscale

Tailscale creates secure private networks (called tailnets) that connect your devices. By default, Tailscale organizes devices into tailnets based on [identity provider][docs-sso-providers] domains. This creates natural boundaries between different organizations:

* Devices in different tailnets cannot know about or connect to each other by default.
* Each tailnet has its own [tailnet policy file][docs-tailnet-policy-file] and [access controls][docs-access-control].
* Cross-tailnet access requires explicit [sharing of devices][docs-sharing].

These boundaries ensure that your organization's devices remain private and inaccessible to users in other organizations, even if they also use Tailscale.

> Note:
>
> When you create a Tailscale account using an [identity provider][docs-sso-providers] with a domain that you own or through a GitHub organization, Tailscale recognizes users as belonging to the same organization. As a result, they will be added to the same tailnet.

The visibility of devices within a tailnet is governed by the tailnet policy file, which defines access controls determining which devices can communicate with each other. This follows a deny-by-default security model, meaning that two devices can only connect if an access rule explicitly lets it.

> Warning:
>
> Although access control policies in Tailscale follow a deny-by-default security model, the default access control policy is to [allow all devices within a tailnet to connect to each other][docs-grants-allow-all].

## Default device visibility

When you create a new tailnet, the default access control policy lets all devices communicate with all other devices. This default policy also lets any device know about all other devices in the tailnet. For example, all other devices appear when running tailscale status or reviewing devices in all Tailscale clients.

You can restrict which devices know about each other by implementing more prescriptive access control policies to limit which devices can *access* or *communicate* with other devices.

If you'd like to restrict which devices can be accessed, implementing more prescriptive access control policies will limit which devices can *access* or *communicate* with other devices.

## Device visibility principles

Tailscale implements a concept called *netmap trimming* that determines which devices appear in your Tailscale client. This mechanism helps keep larger tailnets manageable and enhances privacy by showing you only the devices relevant to your work. Your device's visible network map includes:

* Devices that your device can connect to as permitted by the tailnet policy file. This includes both devices in your tailnet and devices shared with you from other tailnets.
* [Exit nodes][docs-exit-nodes] that your device can use, as permitted by your tailnet policy file.
* All devices authenticated with the same user identity as your current device, even if the tailnet policy file doesn't permit you to connect to them. This lets you use [Taildrop][docs-taildrop] if it's enabled in your tailnet.
* All devices that can connect to your device, even if you aren't permitted to connect to them. This visibility enables Tailscale to establish direct connections in as many environments as possible.
