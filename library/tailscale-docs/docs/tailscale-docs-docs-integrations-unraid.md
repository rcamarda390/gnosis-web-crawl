---
title: "Access Unraid NAS from anywhere"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/unraid.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access Unraid NAS from anywhere."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-unraid-2.md
---

# Access Unraid NAS from anywhere

> Source: https://tailscale.com/docs/integrations/unraid.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Unraid NAS from anywhere.

Last validated Jan 5, 2026

[Unraid][xt-unraid] is a Linux-based network-attached storage (NAS) operating system. Official support for Tailscale was added in Unraid v7.

Unraid lets you:

* Pool multiple, mismatched-sized drives into a single array or volume.
* Use a wide variety of features for remote management.
* Use built-in Docker support for many apps.
* Use advanced virtual machine engine tools such as [libvirt][xt-libvirt] and [QEMU][xt-qemu] to support PCI passthrough for high performance-gaming VMs.

For more information, refer to [Unraid's Tailscale][xt-unraid-tailscale] documentation.

## Requirements

* At least one Unraid server with administrative access.
* An existing tailnet. For instructions, refer to [Tailscale quickstart][docs-install].
* You must be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet for some actions needed in the admin console.

## Install Tailscale in Unraid

> Note:
>
> We recommend the Tailscale (Plugin) which Derek Kaser maintains on behalf of Unraid.

1. Open the Unraid web interface.
2. Select the Apps menu.
   1. If this is a brand new Unraid server, select the Install Community Applications plugin option.
   2. Search for the Tailscale plugin.
   3. Select the app labeled Tailscale (Plugin). Make sure you select this plugin and ignore the other legacy options, such as Docker.
   4. Select Install.
   5. After the plugin is installed, select the Settings menu in the Unraid web interface.
   6. Go to the Network Services section and select Tailscale.
   7. Select Reauthenticate > Connect to add the server to your tailnet. A message might display indicating that the Tailscale key will expire. This message is normal and key expiry can be disabled. For more information, refer to [Key expiry][docs-key-expiry].
3. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console and verify that the Unraid server is added.

   > Note:
   >
   > If [device approval][docs-device-approval] is enabled, you might need to approve the server from the [Machines](https://console.tailscale.com/admin/machines) page of the admin console to let the Unraid server to communicate with other devices in your tailnet.

From the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, you can locate the tailnet 100.x.y.z IP address for the Unraid server. Use that address, or the tailnet hostname, such as tower, to connect to the Unraid user interface from another device in your tailnet, using a web browser.
