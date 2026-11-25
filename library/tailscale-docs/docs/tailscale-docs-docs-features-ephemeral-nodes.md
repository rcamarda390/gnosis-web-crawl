---
title: "Ephemeral nodes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/ephemeral-nodes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Ephemeral nodes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-ephemeral-nodes-2.md
---

# Ephemeral nodes

> Source: https://tailscale.com/docs/features/ephemeral-nodes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ephemeral nodes.

Last validated Dec 4, 2025

> Tip:
>
> Ephemeral node usage is included at no cost up to a monthly limit (measured in minutes), which varies by [pricing plan][co-pricing].
>
> If an ephemeral node is present in the tailnet for four or more hours, it will not count against your balance of ephemeral minutes, and will count as a standard [tagged device][docs-tailnet-policy-tags] instead.

Ephemeral nodes make it easier to connect and then clean up short-lived devices such as containers, cloud functions, or CI/CD systems that spin up and spin down on a regular basis.

By default, when you add a new device to your Tailscale network, it appears in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and in Tailscale client apps. However, short-lived devices can make your network difficult to check, as devices remain in the admin console until removed.

Ephemeral nodes differ from regular nodes in a few ways:

* They are auto-removed from your network after a short period of inactivity. The next time an ephemeral node is created, it will have a new IP address.
* They are immediately removed from your network if you run [tailscale logout][docs-cli-logout].
* They can only be created using [ephemeral auth keys][docs-auth-keys] (not through the regular authentication flow) or by running the tailscaled daemon with the
  state=mem: flag.

To avoid updating [every device's netmap][docs-device-visibility-see-devices] when an ephemeral device is added to the Tailscale network, consider using an ephemeral [tagged auth key][docs-tags-auth-key-tag], and update [access control policies][docs-access-control] to restrict what tagged devices can access. If you are deploying multiple instances of the same container, use a [reusable auth key][docs-auth-keys] instead of baking the Tailscale node key into the container image to avoid [duplicate devices][docs-troubleshooting-same-ip-address].

## Ephemeral nodes (continued 1)

You can identify ephemeral nodes in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console by looking for an "Ephemeral" badge underneath the device name.

## Step 1: Generate an ephemeral auth key

To create an ephemeral node, you'll first need to generate an ephemeral auth key from the [Keys](https://console.tailscale.com/admin/settings/keys) of the admin console.

The Settings page of the admin console with the 'Generate auth key' dialog. The setting for ephemeral keys toggled on.

> Note:
>
> Be careful with auth keys! These can be very dangerous if stolen.
> They're best kept in a key vault product specially designed for the purpose.

> Note:

## Step 2: Configure your infrastructure to use the key

The simplest way to do this is to update your usual scripts to use the new auth key:

```shell
sudo tailscale up --auth-key=<your ephemeral key>
```

Instructions vary by platform. Refer to our guides on setting up common platforms:

* [Tailscale on Heroku][docs-tailscale-on-heroku]
* [Tailscale on Google Cloud Run][docs-tailscale-on-gcr]
* [Tailscale on GitHub Actions][bl-gh-actions-and-tailscale]
* [Tailscale on AWS Lambda][docs-tailscale-on-aws-lambda]
* [Tailscale on Kubernetes][docs-kubernetes]

## Step 3: Trigger a build

The next time your infrastructure spins up a new device, it appears in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console as an ephemeral node. It will be able to connect to your network, and will be auto-removed shortly after going offline.
