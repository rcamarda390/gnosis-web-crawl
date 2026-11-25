---
title: "DNS in Tailscale: Tailscale DNS settings (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/dns-in-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DNS in Tailscale: Tailscale DNS settings (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-3.md
---

# DNS in Tailscale

> Source: https://tailscale.com/docs/reference/dns-in-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DNS in Tailscale: Tailscale DNS settings (cont. 1).

## Tailscale DNS settings (cont. 1)

You can also set a personalized DNS nameserver, such as [NextDNS][docs-nextdns] or [Control D][docs-control-d], as your global nameserver. These nameservers are available when you add a nameserver using the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.

Tailscale considers each global DNS nameserver's list of addresses as one entity. For example, if you add one of Google's nameservers, Tailscale automatically includes all of Google's nameserver addresses. This is true whether you add the addresses manually or through the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.

The DNS page of the admin console with the section for Nameservers. The 'Add nameservers' dropdown listing public global DNS options.

It's best practice to use more than one global nameserver (which can be from the same provider) to ensure redundancy. However, keep in mind that using multiple global nameservers can bypass explicit content restrictions if they aren't the same across all the nameservers.

By default, your tailnet's devices use their local DNS settings for all queries. To force clients to always use the nameservers you define, you can enable the Override DNS servers toggle.

> Note:
>
> Unless your nameservers are public, or using [Tailscale IP addresses][docs-ip-and-dns-addresses], you probably need to configure [subnet routing][docs-subnets] to allow your devices to reach the private DNS servers.

##### Nameservers and exit nodes

By default, when you configure a device to use an exit node, the device also uses the exit node as a DNS resolver for all domains, regardless of configuration of global and restricted (split DNS) nameservers.

You can override this behavior per nameserver through the admin console by configuring the nameserver to be included when devices are using an exit node.

To include a nameserver in DNS resolution for devices using an exit node:

## Tailscale DNS settings (cont. 2)

1. Go to the [DNS](https://console.tailscale.com/admin/dns) of the admin console.
2. Locate the Nameservers section, then select the three dots next to the nameserver to enable. This opens the Edit nameserver options.
3. Enable the Use with exit node setting.
4. Select Save.

You can also enable this setting when adding a nameserver through the Add nameserver dialog.

#### Search domains

> Warning:
>
> Only devices running Tailscale v1.34 or later can use search domains.

Search domains provide a convenient way for users to access local network resources without having to specify the full domain path every time they connect to a resource. A user can specify a list of domain suffixes that are automatically appended to any domain name that is not a fully qualified domain name (FQDN).

For example, if a tailnet has example.com and test.com configured as search domains, and a user enters the phrase server, Tailscale uses the phrase to search for server.example.com against the tailnet's configured nameservers (such as 8.8.8.8 or 1.1.1.1). If no match is returned, it searches for server.test.com against the tailnet's configured nameservers.

The DNS page of the admin console with the Search Domains section. Listing several example domains.

* When [MagicDNS][ar-magicdns] is enabled, it is always the first domain in the Search Domains list. This is not configurable by a user.
* You can add, reorder, modify, and remove your search domains.
