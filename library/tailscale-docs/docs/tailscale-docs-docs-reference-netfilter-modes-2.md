---
title: "Tailscale netfilter modes: nodivert"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/netfilter-modes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale netfilter modes: nodivert."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-netfilter-modes.md
---

# Tailscale netfilter modes

> Source: https://tailscale.com/docs/reference/netfilter-modes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale netfilter modes: nodivert.

## nodivert

No divert (nodivert) mode creates Tailscale's firewall rules but does not activate them. The rules exist, but traffic doesn't automatically flow through them.

How this works depends on which tool is in use:

* With iptables: Tailscale creates its custom chains but does not insert jump rules into the built-in chains.
* With nftables: Tailscale creates its table and chains but does not register them at hooks.

Use nodivert mode when you need to:

* Control the order of firewall rules so that your custom rules are evaluated before Tailscale's rules.
* Add exceptions to Tailscale's default behavior of dropping [CGNAT][xt-cgnat] traffic that does not pass through the tailscale0 interface.
* Prevent [tailscaled][docs-tailscaled] from periodically repositioning its rules for early evaluation.

> Warning:
>
> When using nodivert mode, Tailscale's rules exist but are not referenced. You must manually configure your firewall to direct traffic through Tailscale's rules. With iptables, this means adding jump rules to the built-in chains. With nftables, this means registering Tailscale's chains at the appropriate hooks.

> Note:
>
> Before using nodivert to disable dropping of CGNAT traffic, consider if [disabling the CGNAT drop rule][docs-cgnat-interoperability] satisfies your needs.

## off

Use the off mode to prevent Tailscale from making any changes to netfilter. There's usually not a good reason to set the netfilter mode to off. When using this mode, Tailscale makes no changes to iptables or nftables. You must write all required firewall rules yourself, including the rules that Tailscale would normally create in its chains.

> Warning:
>
> Only use off mode if you have a specific requirement that nodivert cannot address. With netfilter mode set to off, you are responsible for:
>
> * Accepting traffic on the tailscale0 interface.
> * Accepting UDP traffic on Tailscale's listening port.
> * Configuring NAT rules for subnet routing and exit node functionality.

[ar-nodivert]: #nodivert

[ar-off]: #off

[ar-on]: #on

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-cgnat-interoperability]: /docs/reference/cgnat-interoperability

[docs-cli]: /docs/reference/tailscale-cli

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-subnets]: /docs/features/subnet-routers

[docs-tailscaled]: /docs/reference/tailscaled

[xt-cgnat]: https://en.wikipedia.org/wiki/Carrier-grade_NAT

[xt-iptables]: https://netfilter.org/projects/iptables/

[xt-netfilter]: https://www.netfilter.org/documentation/

[xt-netfilter-chains]: https://wiki.nftables.org/wiki-nftables/index.php/Configuring_chains

[xt-netfilter-jumps]: https://wiki.nftables.org/wiki-nftables/index.php/Jumping_to_chain

[xt-nftables]: https://wiki.nftables.org/wiki-nftables/index.php
