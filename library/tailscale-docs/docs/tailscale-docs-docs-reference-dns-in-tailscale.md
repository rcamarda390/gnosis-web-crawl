---
title: "DNS in Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/dns-in-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DNS in Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-2.md
---

# DNS in Tailscale

> Source: https://tailscale.com/docs/reference/dns-in-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DNS in Tailscale.

Last validated Nov 9, 2026

> Note: Managing DNS is available for [all plans](https://tailscale.com/pricing).

Tailscale provides each device on your Tailscale network (known as a tailnet) with [a unique IP address][docs-ip-and-dns-addresses] that stays the same no matter where your devices are. However, IP addresses aren't very memorable, and can be unwieldy to work with. You can map [Tailscale IP addresses][docs-tailscale-ip-addresses] to human-readable names using DNS.

## Manage DNS in Tailscale

> Note:
>
> Clients must be configured to [use Tailscale DNS settings][docs-client-preferences-use-tailscale-dns-settings] for the settings on this page to take effect.

You can manage DNS for your tailnet using [MagicDNS][ar-magicdns], your [tailnet DNS settings][ar-tailscale-dns-settings], or [public DNS records][ar-use-public-dns-records]. You can also use the [tailscale dns][docs-cli-dns] command.

## MagicDNS

You can leverage Tailscale's MagicDNS feature, which is enabled by default, to automatically assign DNS names for devices in your tailnet.

The MagicDNS setting determines whether your tailnet uses [MagicDNS][docs-magicdns] to automatically assign DNS names to devices in your tailnet. MagicDNS is optional and not required to use other DNS settings.

> Warning:
>
> It's not possible to add arbitrary records to MagicDNS. Subscribe to or comment on [this GitHub issue for updates][xt-gh-tailscale-issue-1543].

[Read more about MagicDNS →][docs-magicdns]

## Tailscale DNS settings

You can manage the DNS settings for your tailnet from the [DNS](https://console.tailscale.com/admin/dns) page of the admin console. This includes settings for [MagicDNS][ar-magicdns], nameservers, and search domains.

The DNS page of the admin console with the sections for MagicDNS and nameservers.

#### Nameservers

Nameservers are the IPv4 or IPv6 addresses of the DNS servers you want devices to use when connected to your tailnet. You can use public nameservers or private name servers that include mappings for devices in your private network.

There are two types of nameservers: [restricted nameservers][ar-the-order-of-dns-resolvers] and [global nameservers][ar-global-nameservers].

##### Restricted nameservers

A restricted nameserver only applies to DNS queries matching a specific search domain. Using a restricted nameserver is also known as split DNS.

An example of a split DNS scenario would be if you configure 1.1.1.1 as a nameserver for the domain example.com. This tells devices in your tailnet to only use the 1.1.1.1 name server to look up DNS queries that match *.example.com (such as foo.example.com and bar.example.com).

##### Global nameservers

A global nameserver handles DNS queries for any domain. You can use a public DNS nameserver or run your own that to include additional DNS mappings.

When you use a public global nameserver, such as Cloudflare or Google, Tailscale automatically uses DNS-over-HTTPS (DoH) to ensure your DNS queries are encrypted before traversing the internet.

Some [public global DNS nameservers][xt-wikipedia-public-recursive-name-server] include:

* [Quad9][xt-quad9-access-using-ssh]: 9.9.9.9, 149.112.112.112, 2620:fe::fe, and 2620:fe::9.
* [Google][xt-google-public-dns]: 8.8.8.8, 8.8.4.4, 2001:4860:4860::8888, and 2001:4860:4860::8844.
* [Cloudflare][xt-cloudflare-what-is-1.1.1.1]: 1.1.1.1, 1.0.0.1, 2606:4700:4700::1111, and 2606:4700:4700::1001.
