---
title: "Device connectivity: IPv6"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/device-connectivity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Device connectivity: IPv6."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity-4.md
---

# Device connectivity

> Source: https://tailscale.com/docs/reference/device-connectivity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device connectivity: IPv6.

## IPv6

The IPv6 field shows whether the device supports IPv6. It includes the device's public IPv6 address and port number if it does.

| Value              | Meaning                                                                             | Interpretation                                                                                                                                              |
| ---------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Yes, <IPv6 address>  | The device has an IPv6 address and port number.                                         | The device has outbound connectivity, which is critical for getting direct connections.                                                                         |
| No                     | The device doesn't have an IPv6 address, and the operating system doesn't support IPv6. | The device doesn't have IPv6 support and might or might not have outbound connectivity using IPv4.                                                              |
| No, but OS has support | The device doesn't have an IPv6 address, but the operating system supports IPv6.        | The device either doesn't have outbound connectivity or is using IPv4. It can still access other devices using their [tailnet IPv6 address][docs-tailnet-ipv6]. |

## Mapping varies by destination IP address

The MappingVariesByDestIP field states whether the device's IP address differs between [DERP][docs-derp-relay-servers] relay servers. It's the most important field to determine why a device isn't using direct connections.

| Value | Meaning                                                                                 | Interpretation                                                                                                                                                                                                                                                                                                         |
| --------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| True      | The device's IP address and port number combination varies between DERP relay servers.      | If two DERP relay servers return different results, it indicates that the device is behind a [hard NAT][ar-hard-nat] that randomly selects the port IP address and port number combination. Hard NAT makes it difficult for Tailscale to enable direct connections, so the device is likely using a DERP relay server. |
| False     | The device's IP address and port number combination are the same across DERP relay servers. | If all DERP relay servers return the same result, it indicates that the device either has no NAT or is behind an [easy NAT][ar-easy-nat]. The device is likely to use direct connections.                                                                                                                              |
