---
title: "Connection types: Hard NAT"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/connection-types.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connection types: Hard NAT."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types-3.md
---

# Connection types

> Source: https://tailscale.com/docs/reference/connection-types.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connection types: Hard NAT.

## Hard NAT

[Hard NAT][docs-hard-nat] scenarios make establishing direct connections difficult, and sometimes impossible. Hard NAT refers to a network scenario in which a device is behind a gateway with two characteristics that break peer-to-peer connections: each outbound connection gets its own port mapping that only accepts replies from that specific destination, and each connection uses a different external port that outside devices cannot predict. Tailscale can't establish a direct connection if both devices are behind a hard NAT.

But, even when a device is behind a hard NAT, you can take steps to improve the chances of establishing a direct connection.

#### Home and small office networks

On many routers, there are settings you can adjust to make direct connections more likely. For example, you can enable NAT-PMP or UPnP port mapping on your router to give Tailscale more predictable, reachable ports. This facilitates static port mapping to keep port numbers predictable. Predictable port numbers make it easier for Tailscale to reliably establish direct connections through a firewall.

By default, opening UDP port 41641 on a device's public IP address ensures a direct connection from any peer device, where possible. You can change this port number by passing --port=<number> to [tailscaled][docs-tailscaled]. On Linux, you can set this in /etc/defaults/tailscaled.

#### Cloud platforms and NAT gateways

Many cloud platforms, such as [AWS][docs-aws-reference-architecture], use NAT gateways that can behave like hard NATs. When devices are behind these gateways, relayed connections are often the result.

To improve the odds of direct connections, you can:

* Expose public IP addresses (dynamic or static) for your Tailscale devices.
* Ensure that UDP port 41641 is not blocked.

## Hard NAT (cont. 1)

If you can't make these changes, you can set up a [Tailscale Peer Relay][docs-peer-relays] server to relay communication between your devices. A peer relay server is generally faster than a DERP server and runs within your own infrastructure (so there's no need to traverse gateways or egress traffic).

#### Exit nodes and Terraform

For devices such as [exit nodes][docs-exit-nodes] that intentionally egress through a NAT gateway, you can use Tailscale's Terraform templates to:

* Route incoming traffic through the public interface.
* Route outgoing traffic through the NAT gateway.

Contact the Tailscale Solutions Engineering team at se@tailscale.com for assistance deploying this. This enables the egress traffic to have a predictable public IP address, but the ingress traffic establishes a direct connection to the exit node. This pattern also applies for other Tailscale connectors, including subnet routers and app connectors.

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[docs-aws-reference-architecture]: /docs/reference/reference-architectures/aws

[docs-cli-ping]: /docs/reference/tailscale-cli#ping

[docs-cli-status]: /docs/reference/tailscale-cli#status

[docs-connect-to-devices]: /docs/how-to/connect-to-devices

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-hard-nat]: /docs/reference/device-connectivity#hard-nat

[docs-peer-relays]: /docs/features/peer-relay

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscaled]: /docs/reference/tailscaled

[docs-troubleshoot-connectivity]: /docs/reference/troubleshooting/connectivity

[docs-wireguard]: /docs/concepts/wireguard

[xt-fortinet-docs-qos]: https://www.fortinet.com/resources/cyberglossary/qos-quality-of-service
