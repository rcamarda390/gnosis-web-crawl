---
title: "MagicDNS"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/magicdns.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MagicDNS."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-magicdns-2.md
---

# MagicDNS

> Source: https://tailscale.com/docs/features/magicdns.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MagicDNS.

Last validated Jan 5, 2026

MagicDNS automatically registers DNS names for devices in your network.

> Note: MagicDNS is available for [all plans](https://tailscale.com/pricing).

If you add a new web server called my-server to your network, you no longer need to use its Tailscale IP: using the name my-server in your browser's address bar or on the command line will work.

Example of a browser window with 'my-server' and a port number in the address bar.

> Note:
>
> MagicDNS does not require a [DNS nameserver][docs-dns-using-settings] if running Tailscale v1.20 or later. Otherwise, your network must have at least one DNS nameserver set in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console. These nameservers will receive all DNS queries not handled by MagicDNS.

## Enabling MagicDNS

Tailnets created on or after October 20, 2022 have MagicDNS enabled by default.

If not already enabled, you can enable MagicDNS in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console:

The 'Enable MagicDNS' button on the admin console.

## Accessing devices over MagicDNS

Once MagicDNS is enabled, any device signed in to your network can access other devices by using their [machine name][docs-machine-names]. For example, if you have a server named "monitoring":

* To SSH into it, run ssh username@monitoring
* To ping it, run ping monitoring
* To open it in your browser, type monitoring in your address bar.

> Note:
>
> Some CLI tools on macOS such as host or nslookup circumvent system DNS resolution, and will not work with MagicDNS. For example, host johns-iphone-6s will not work on macOS, even if ping johns-iphone-6s will.

> Note:
>
> Devices that are [shared with you][docs-sharing] are only accessible via MagicDNS on Tailscale v1.4 or later. You must also use the shared device's [full domain name][ar-fqnd-vs-machine-name]. For example, ping webserver.example2.ts.net.

## Assigning and editing machine names

MagicDNS automatically uses a device's [machine name][docs-machine-names] as part of the DNS entry. If you change your device's name, the MagicDNS entry will automatically change.

If you have a specific name you'd like to use to reference your device, then [edit the machine name][docs-machine-names-renaming-a-machine] of the device.
