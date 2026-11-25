---
title: "Using OPNsense with Tailscale: Update Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/opnsense.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using OPNsense with Tailscale: Update Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-opnsense.md
---

# Using OPNsense with Tailscale

> Source: https://tailscale.com/docs/install/opnsense.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using OPNsense with Tailscale: Update Tailscale.

## Update Tailscale

To update Tailscale perform the following steps as the root user:

```shell
# opnsense-code ports
# cd /usr/ports/security/tailscale
# make deinstall
# make clean
# make install
# service tailscaled restart
```

This might take a few minutes depending on the strength of the CPU in use. Verify Tailscale updated using tailscale version. Sometimes it is necessary to restart the tailscaled service with service tailscaled restart.

## Direct Connections for LAN Clients

As a router/firewall, OPNsense may also be providing internet connectivity for LAN devices which themselves have a Tailscale client installed. The NAT implementation in OPNsense is an [Endpoint-Dependent Mapping, or "hard" NAT][bl-how-nat-traversal-works], which means that LAN devices have difficulty making direct connections and often resort to [DERP Relays][docs-derp-servers].

There are a few options in which OPNsense can enable devices on the LAN to make direct connections to remote Tailscale nodes. Static NAT port mapping and NAT-PMP.

## Static NAT port mapping

> Note:
>
> As of [OPNsense Community Edition 26.7.2][xt-opnsense-ce-eim], OPNsense includes *"endpoint-independent" support for UDP translations (full cone NAT) in source NAT*.
>
> These "full-cone" NAT mappings can replace the randomizeClientPort suggestion for earlier versions.

By default, OPNsense software rewrites the source port on all outgoing connections to enhance security and prevent direct exposure of internal port numbers.

Static port mapping in OPNsense involves creating a fixed association between a specific external port number and an internal IP address and port, allowing incoming traffic to be directed to the correct destination within the local network.

Go to Firewall > NAT, Outbound tab. Select Hybrid Outbound NAT rule generation. Select Save. Select ↑ Add to create a new NAT rule to the top of the list.

Configure the rule to match UDP traffic as shown below. Note, for each rule, select the appropriate Address Family (IP version), IPv4 for one and IPv6 for the other.

Example Static NAT port mapping configuration in Firewall : NAT : Outbound

Check Static Port in the Translation section of the page. Select Save. Select Apply Changes.

In your ACLs, set [randomizeClientPort][docs-policy-syntax-network-policy-options].

```json
{
  // Other configurations
  "randomizeClientPort": true
}
```

From the command line, use tailscale ping node to verify the connection path between two nodes. Also useful in this scenario is tailscale netcheck.

## NAT-PMP

NAT-PMP is a protocol by which LAN clients can ask the firewall to temporarily create port mappings.

Enable the UPnP service and Allow NAT-PMP Port Mapping in Services > Universal Plug and Play. Only NAT-PMP is needed for Tailscale's use, but enabling UPnP can be helpful for other applications like gaming consoles.

Enabling Allow NAT-PMP Port Mapping in Services : Universal Plug and Play : Settings

## Further reading

Setting up [subnet routing][docs-subnets] or acting as an [exit node][docs-exit-nodes] may be of interest for a router using OPNsense.

## Special thanks

Special thanks to GitHub user [@newmy-de][xt-gh-newmy-de] who helped us provide these installation instructions.

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[docs-policy-syntax-network-policy-options]: /docs/reference/syntax/policy-file#network-policy-options

[docs-derp-servers]: /docs/reference/derp-servers

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-subnets]: /docs/features/subnet-routers

[xt-freebsd-install]: https://docs.freebsd.org/en/books/handbook/ports

[xt-gh-newmy-de]: https://github.com/newmy-de

[xt-opnsense-ce-eim]: https://docs.opnsense.org/releases/CE_26.7.html#august-12-2026

[xt-opnsense-included]: https://docs.opnsense.org/manual/software_included.html

[xt-opnsense]: https://opnsense.org
