---
title: "Access TrueNAS SCALE from anywhere"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/truenas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access TrueNAS SCALE from anywhere."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-truenas-2.md
---

# Access TrueNAS SCALE from anywhere

> Source: https://tailscale.com/docs/integrations/truenas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access TrueNAS SCALE from anywhere.

Last validated Sep 19, 2025

[TrueNAS SCALE][xt-truenas-scale] is a Linux-based network-attached storage (NAS) operating system maintained by [iX Systems][xt-ix-systems]. It provides OpenZFS storage technology and lets users run self-hosted applications, remote offsite backups, and virtual machine management capabilities. You can connect your TrueNAS SCALE server to a Tailscale network (known as a tailnet) and securely configure multiple TrueNAS SCALE servers for ZFS replication.

> Note:
>
> There are two kinds of TrueNAS offerings. TrueNAS SCALE is the Linux version and is what we recommend for use with Tailscale. TrueNAS SCALE uses our officially supported and maintained [Tailscale Docker image][xt-docker-tailscale].
>
> TrueNAS Core is the BSD version and is not officially supported. The FreeBSD versions of Tailscale for TrueNAS Core is community-maintained, and the client is available in [FreshPorts][xt-freshports-tailscale].

## Requirements

* At least one TrueNAS SCALE server with administrative access.
* An existing tailnet with admin access. For instructions, refer to [Tailscale quickstart][docs-install].
* You must be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet for some actions needed in the admin console.

## Generate authentication keys

There are multiple ways of [adding new devices][docs-device-add] to a tailnet. For servers, such as TrueNAS SCALE, we recommend generating and using [authentication (auth) keys][docs-auth-keys]. Specifying an auth key during Tailscale setup will automatically join the device to your tailnet.

To generate an auth key:

1. Go to the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console and select Generate auth key.
2. In the Description field, enter a name for the TrueNAS SCALE server.
3. (Optional) Toggle Reusable to on if you want to assign the same auth key to multiple TrueNAS SCALE servers if you plan on adding multiple TrueNAS SCALE server to your tailnet.

## Install and configure Tailscale

1. Open TrueNAS SCALE and select the Apps tab.
2. Select Check for available apps, then find and install the Tailscale app.

> Note:
>
> If this is not a new set up, the Check for available apps button may not appear.

1. Select Edit for the Tailscale app.
2. In the Auth Key field, add the authentication key you generated in the previous section.
3. In the Hostname field, enter the hostname for the server in the tailnet.
4. Check the Userspace box.
5. Select Save.

You can now verify that your TrueNAS SCALE server is connected to the tailnet in the Tailscale by going to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and verifying that you can find the TrueNAS SCALE server in your tailnet.

## Route tailnet traffic through TrueNAS

You can configure TrueNAS SCALE as an [exit node][docs-exit-nodes] to route traffic for other devices in the tailnet through your TrueNAS SCALE server. This is useful when accessing untrusted Wi-Fi in a cafe or using an online service (such as banking) only available in your home country from overseas.

1. Open TrueNAS SCALE.
   1. Select the Apps tab and open the Tailscale app settings.
   2. Check the Exit node box.
2. Go to the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
   1. Locate the TrueNAS SCALE server in the list. It should display the Exit Node badge.
   2. Select the  menu, then select Edit route settings.
   3. Check the Use as exit node box, then select Save.

To allow other devices to use the TrueNAS SCALE server as an exit node, refer to [Use exit nodes][docs-quick-exit-nodes-use].
