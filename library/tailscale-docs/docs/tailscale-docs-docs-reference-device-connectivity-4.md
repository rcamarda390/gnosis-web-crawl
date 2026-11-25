---
title: "Device connectivity: Mapping varies by destination IP address (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/device-connectivity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Device connectivity: Mapping varies by destination IP address (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity-3.md
---

# Device connectivity

> Source: https://tailscale.com/docs/reference/device-connectivity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device connectivity: Mapping varies by destination IP address (cont. 1).

## Mapping varies by destination IP address (cont. 1)

When Tailscale starts a connection, it contacts multiple DERP relay servers to obtain the outbound IP address and port combination. Each DERP relay server reports this information back to Tailscale.

If the outbound IP address varies between DERP servers, it indicates that the device is behind a NAT that varies the IP addresses between destinations. This is sometimes referred to as [hard NAT][ar-hard-nat].

If the outbound IP address is the same between DERP servers, it indicates that the device is behind an [easy NAT][ar-easy-nat] or [no NAT][ar-no-nat].

It's difficult to distinguish between an easy NAT and no NAT. In the cases where a device has no NAT, the device itself has the same public IP address that it reported to the STUN servers, as well as predictable ports. In many scenarios, this means the public interface is directly attached to the client on which Tailscale is installed. However, this doesn't always mean the IP address is available locally in the operating system. In some scenarios (such as with AWS EC2), the public IP address is not available directly in the operating system but is attached directly to the host.

## Port mapping

The PortMapping field indicates which port mapping protocols the current device supports. If a device is using any of the following port mapping protocols, it is generally considered to be [easy NAT][ar-easy-nat].

| Value | Meaning                                                                     |
| --------- | ------------------------------------------------------------------------------- |
| UPnP      | The current device supports port mapping using [UPnP][xt-wikipedia-uPNP].       |
| NAT-PMP   | The current device supports port mapping using [NAT-PMP][xt-wikipedia-NAT-PMP]. |
| PCP       | The current device supports port mapping using [PCP][xt-wikipedia-PCP].         |
| False     | The current device doesn't support any of the three port mapping services.      |

The device likely cannot use direct connections if the value is false.

UPnP, NAT-PMP, and PCP are all different mechanisms that allow a device behind a NAT to open external ports to help with direct connections.

If the PortMapping field is false, the device cannot open external ports behind the NAT device, which makes creating direct connections difficult and likely leads to a [hard NAT][ar-hard-nat] circumstance.

If the device supports any of the three port mapping protocols, it might be able to use direct connections, even if the IP address varies between DERP relay servers (that is, [MappingVariesByDestIP][ar-mapping-varies-by-destination-ip-address] is true).

[ar-easy-nat]: #easy-nat

[ar-hard-nat]: #hard-nat

[ar-ipv4]: #ipv4

[ar-ipv6]: #ipv6

[ar-mapping-varies-by-destination-ip-address]: #mapping-varies-by-destination-ip-address

[ar-no-nat]: #no-nat

[ar-port-mapping]: #port-mapping

[ar-udp]: #udp

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[docs-derp-relay-servers]: /docs/reference/derp-servers

[docs-peer-relays]: /docs/features/peer-relay

[docs-tailnet-ipv6]: /docs/concepts/ipv6

[docs-tailscale-netcheck]: /docs/reference/tailscale-cli#netcheck

## Port mapping (cont. 1)

[docs-tailscale-status]: /docs/reference/tailscale-cli#status

[docs-tailscaled]: /docs/reference/tailscaled

[docs-troubleshoot-connectivity]: /docs/reference/troubleshooting/connectivity

[docs-types-of-connections]: /docs/reference/connection-types

[docs-what-is-stun]: /docs/reference/stun-protocol

[xt-rfc-3489-full-cone-nat]: https://www.rfc-editor.org/rfc/rfc3489.html#section-5

[xt-rfc-5128-hairpinning]: https://www.rfc-editor.org/rfc/rfc5128.html#section-5.4

[xt-rfc-4380-ipv6-nat]: https://www.rfc-editor.org/rfc/rfc4380.html

[xt-rfc-3027-nat-complications]: https://www.rfc-editor.org/rfc/rfc3027.html

[xt-wikipedia-NAT-PMP]: https://en.wikipedia.org/wiki/NAT_Port_Mapping_Protocol

[xt-wikipedia-PCP]: https://en.wikipedia.org/wiki/Port_Control_Protocol

[xt-wikipedia-uPNP]: https://en.wikipedia.org/wiki/Universal_Plug_and_Play
