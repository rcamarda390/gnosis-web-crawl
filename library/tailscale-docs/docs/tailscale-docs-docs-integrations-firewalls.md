---
title: "Using Tailscale with your firewall"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/firewalls.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using Tailscale with your firewall."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls-2.md
---

# Using Tailscale with your firewall

> Source: https://tailscale.com/docs/integrations/firewalls.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Tailscale with your firewall.

Last validated Jan 28, 2026

Most of the time, Tailscale works with existing firewalls without additional configuration. Thanks to [NAT traversal][bl-how-nat-traversal-works], devices in a Tailscale network (known as a tailnet) can connect directly peer to peer, even through firewalls. When this isn't the case, you can usually resolve it by [opening a firewall port to establish a direct connection][docs-firewall-ports].

For some firewalls, though, it is particularly difficult to establish a direct connection, so your traffic relies on [DERP relay servers][docs-derp-servers] as a fallback, which might lead to slower connections. Refer to the list below for known issues and workarounds when using Tailscale with your firewall provider.

> Tip:
>
> You can set up a Tailscale Peer Relay server to help devices connect when direct connections aren't possible. These are relay servers that you host on your own infrastructure. For more information, refer to the [Tailscale Peer Relay documentation][docs-peer-relays].

Refer to [connection types in Tailscale][docs-connection-types] to understand how to determine the connection type between two devices in your tailnet.

## Latency vs security

Your organization might have configured a firewall to protect their network from unsolicited, unnecessary, or malicious traffic. Although the workarounds below might help Tailscale to establish direct connectivity between devices, these might also make it easier for other traffic to reach your network. Before implementing any of these changes, consider the pros and cons of making this trade-off between security and latency.

Specifically:

* By enabling NAT-PMP and UPnP, your network can allow in and forward all traffic.
* By opening a firewall port, your network will allow traffic on a certain port and meeting certain rules to leave your network. Restrict this traffic only to what is needed. [Subscribe to this GitHub issue][xt-gh-tailscale-issue-1872] for updates on a Tailscale ruleset.

## Firewall compatibility and workarounds

The following table summarizes the expected behavior of Tailscale with various firewall platforms, along with any known workarounds.

Tailnet devices only connect using a peer relay if you've configured at least one [Tailscale Peer Relay server][docs-peer-relays] in your tailnet and created the appropriate [access control rules][docs-grants] to use them. Tailscale devices try to connect in the following order: directly peer to peer, using a [Tailscale Peer Relay server][docs-peer-relays] if configured, then using a [DERP relay server][docs-derp-servers].

Firewall
Expected behavior
Workaround

Barracuda
Connects using DERP or a peer relay
Increase Max UDP sessions, and open a firewall port

Check Point
Connects directly
n/a

Cisco
Connects using DERP or a peer relay
Open a firewall port

Cisco with Cisco Umbrella Endpoint Security
Connects using DERP or a peer relay
None

Fortinet
Connects using DERP or a peer relay
Randomize port

Fortinet with FortiGate deep packet inspection
Unable to connect to control plane
None

OPNsense
Connects using DERP or a peer relay
Enable NAT-PMP, or static NAT port mappings

pfSense
Connects using DERP or a peer relay
Enable NAT-PMP, or static NAT port mappings

Palo Alto Networks
Connects using DERP or a peer relay
Use Persistent Dynamic IP and Port

Sophos
Connects directly
n/a

UniFi Gateways
Connects using DERP or a peer relay
Allow peer-to-peer traffic

For other firewalls, if your connections are using DERP relays by default, try [opening a port to establish a direct connection][docs-firewall-ports]. You can also set up a [peer relay server][docs-peer-relays] in your tailnet to help devices connect when direct connections aren't possible.

If you experience an issue with a firewall not listed here, or need help configuring a particular firewall with Tailscale, [contact support][co-contact-support].
