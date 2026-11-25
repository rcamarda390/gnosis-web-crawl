---
title: "Connect to external services with IP block lists: Use Tailscale app connectors to improve IP block lists"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/ip-blocklist-relays.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect to external services with IP block lists: Use Tailscale app connectors to improve IP block lists."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-ip-blocklist-relays.md
---

# Connect to external services with IP block lists

> Source: https://tailscale.com/docs/concepts/ip-blocklist-relays.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect to external services with IP block lists: Use Tailscale app connectors to improve IP block lists.

## Use Tailscale app connectors to improve IP block lists

In a pure [Tailscale network][docs-tailnet], you don't need IP block lists because you have something better: [Tailscale's secure IP addresses][docs-tailscale-ip-addresses], which aren't allowed over the physical network. You also have [Tailscale role-based access control policies][docs-access-control], which let you configure which groups of users are allowed to access a particular server. This lets you build something like a central IP block list, using encryption keys instead of IP addresses for protection.

However, most networks are not pure Tailscale, and you eventually need to integrate with a third-party service. Luckily, Tailscale can help you significantly reduce the size of your IP block list (and consequently the surface area for attack) without centralizing your network access. This approach also lets your users access the service from anywhere.

To use Tailscale to improve IP block lists, set up an [app connector][docs-app-connectors] to route traffic for a specific application through a single IP address. This IP address is the only one that needs to be on the IP block list. The app connector acts as a subnet router, providing access to the external service from your Tailscale network.

> Tip:
>
> You can also use a small collection of IP addresses and manage them in your tailnet policy file with an [IP set][docs-ipsets].

[docs-access-control]: /docs/features/access-control

[docs-app-connectors]: /docs/features/app-connectors

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-ipsets]: /docs/features/tailnet-policy-file/ip-sets

[docs-security-hardening]: /docs/reference/best-practices/security

[docs-serverless]: /docs/integration-serverless-apps

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-ip-addresses]: /docs/concepts/tailscale-ip-addresses

[xt-wiki-security-obscurity]: https://en.wikipedia.org/wiki/Security_through_obscurity
