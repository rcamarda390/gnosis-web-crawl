---
title: "Connect devices outside your tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/connect-outside-tailnet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect devices outside your tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connect-outside-tailnet-2.md
---

# Connect devices outside your tailnet

> Source: https://tailscale.com/docs/aperture/connect-outside-tailnet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect devices outside your tailnet.

Last validated Sep 29, 2026

An Aperture gateway resides in a [tailnet][docs-tailnet], and devices in that tailnet can reach it directly. But not every device that needs LLM access can join the tailnet. CI/CD runners, contractor machines, personal devices, and devices in a different tailnet can all connect to Aperture through an embedded Tailscale device that joins your tailnet and proxies local traffic to Aperture. The device does not need Tailscale installed.

There are two ways to do this:

* [An Aperture CLI bridge][ar-connect-bridge] (recommended). The Aperture CLI creates the embedded node for you and launches your coding agent already pointed at it. Use this for interactive coding sessions.
* [ts-unplug][ar-connect-ts-unplug]. A standalone proxy from the [ts-plug repository][xt-gh-ts-plug] that listens on a local port you choose. Use this when you need a fixed local endpoint for tools the Aperture CLI does not launch, such as scripts, CI jobs, or custom API clients.

Both methods authenticate requests using the embedded node's Tailscale identity, not a shared API key. If each person runs their own instance, Aperture attributes activity to individual users.

> Note:
>
> ts-unplug is also referred to as bridge mode or standalone mode. Despite the name, bridge mode is the ts-unplug workflow, not the Aperture CLI bridge feature.

## Use cases

Connect from outside the tailnet when devices cannot or should not join your tailnet directly.

* CI/CD runners: Ephemeral environments like GitHub Actions runners that need LLM access during builds. Use an [auth key][docs-auth-keys] to skip interactive approval.
* Contractor or vendor machines: External collaborators who need Aperture access without joining your organization's tailnet.
* Personal devices: Team members who prefer not to install Tailscale on personal hardware.
* Cross-tailnet access: Devices in a different tailnet that need to reach your Aperture gateway.

For devices that are already in your tailnet, connecting directly requires fewer steps and provides the same per-user identity. Refer to [set up LLM clients][docs-use-your-tools] for connection instructions.

## Connect using an Aperture CLI bridge

A bridge is an embedded Tailscale node that runs inside the Aperture CLI. When you activate a bridge endpoint, the Aperture CLI joins your tailnet, opens a local proxy, and configures the coding agent it launches to use that proxy.

## Prerequisites

Before you begin, confirm you have the following:

* The Aperture CLI. Refer to [install the Aperture CLI][docs-aperture-cli-install].
* The URL of your Aperture gateway. By default, this is http://<aperture-hostname>.<tailnet-name>.ts.net. Find your tailnet DNS name in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
* Permission to approve devices. You must be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to approve the bridge node in the admin console, unless you use an [auth key][docs-auth-keys] to authenticate automatically.

## Step 1: Create a bridge

1. Run aperture, then press s to open settings.

2. Select Bridges, press a, and enter a name for the bridge, such as ci-runner.

## Step 2: Assign the bridge to an endpoint

1. Return to the settings menu and select Aperture Endpoints.

2. Press a, select Bridge, and choose the bridge you created. The Aperture CLI starts connecting through it to http://ai.

   If your gateway uses a different URL, type it on the connection screen and press Enter. If the default URL has already connected, return to Aperture Endpoints, select the connection, and select Change URL.
