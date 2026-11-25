---
title: "What is a tailnet?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is a tailnet?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-2.md
---

# What is a tailnet?

> Source: https://tailscale.com/docs/concepts/tailnet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is a tailnet?.

Last validated Jan 12, 2026

A Tailscale network (known as a tailnet) is a [secure][docs-security-hardening], interconnected collection of users, devices, and resources. Your tailnet is your private space, inaccessible from the public internet. It's akin to a secure conference room where only invited participants can enter. It forms the foundation of Tailscale's approach to networking, providing a flexible yet controlled space for [device connectivity][docs-device-connectivity], resource [sharing][docs-sharing], and collaboration across the internet.

Tailscale creates a tailnet when you first log into Tailscale on any device, be it a phone, personal computer, or virtual machine (VM). Each time you (or another user in your organization) authenticate a device with Tailscale, it adds that device to the tailnet. You can authenticate devices using a Tailscale account (for users) or a [tag][docs-tags] (for service-based devices).

Each tailnet is identified by a [tailnet DNS name][docs-tailnet-name], and used for features like [MagicDNS][docs-magicdns], [HTTPS][docs-enabling-https], and sharing without revealing your organization's identity. You can choose between a [default tailnet name][docs-tailnet-name-default-tailnet-name] (for example, tailfe8c.ts.net) or a [personalized tailnet DNS name][docs-tailnet-name] (such as yak-bebop.ts.net). You can find and manage your tailnet DNS name on the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.

Each device in your tailnet receives a private [Tailscale IP address][docs-100.x-addresses] within the CGNAT (Carrier-Grade Network Address Translation) range. Some addresses within this range are [reserved for Tailscale services][docs-reserved-ip-addresses]. Tailscale IP addresses facilitate direct communication between all your devices, regardless of physical location. It's like having your own personal, secure internet that spans wherever your devices are located.

## What is a tailnet? (continued 1)

> Tip:
>
> Some [pricing plans][co-pricing] extend the functionality of tailnets, allowing businesses and organizations to accommodate numerous devices and users, integrating seamlessly with various identity providers such as [Microsoft Entra ID][docs-sso-microsoft], [Google Workspace][docs-sso-google-workspace], [GitHub organizations][docs-sso-github], or [Okta][docs-sso-okta] tenancies. These integrations streamline user access and resource management based on existing organizational structures.
