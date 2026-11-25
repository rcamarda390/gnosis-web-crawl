---
title: "Tailscale and the OSI model: Physical layer"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-osi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale and the OSI model: Physical layer."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi-3.md
---

# Tailscale and the OSI model

> Source: https://tailscale.com/docs/concepts/tailscale-osi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale and the OSI model: Physical layer.

## Physical layer

Tailscale relies on but does not directly operate on packets or signaling at the physical layer. However, Tailscale is aware of the physical layer in specific ways. For example, Tailscale knows about the differences between Wi-Fi and cellular connections.

[ar-application-layer]: #application-layer

[ar-data-link-layer]: #data-link-layer

[ar-network-layer]: #network-layer

[ar-physical-layer]: #physical-layer

[ar-presentation-layer]: #presentation-layer

[ar-session-layer]: #session-layer

[ar-transport-layer]: #transport-layer

[bl-how-tailscale-works]: /blog/how-tailscale-works

[bl-nat-traversal]: /blog/how-nat-traversal-works

[docs-access-control]: /docs/features/access-control

[docs-acls]: /docs/features/access-control/acls

[docs-api]: /docs/reference/tailscale-api

[docs-app-connectors]: /docs/features/app-connectors

[docs-cli]: /docs/reference/tailscale-cli

[docs-coordination-server]: /docs/reference/glossary#coordination-server

[docs-derp]: /docs/reference/derp-servers

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-funnel]: /docs/features/tailscale-funnel

[docs-grants]: /docs/features/access-control/grants

[docs-ip-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-ipv6]: /docs/concepts/ipv6

[docs-log-mesh-traffic]: /docs/features/logging

[docs-magicdns]: /docs/features/magicdns

[docs-other-vpns]: /docs/reference/faq/other-vpns

[docs-serve]: /docs/features/tailscale-serve

[docs-subnets]: /docs/features/subnet-routers

[docs-taildrive]: /docs/features/taildrive

[docs-taildrop]: /docs/features/taildrop

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-ip-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-web-interface]: /docs/features/client/device-web-interface

[docs-wireguard]: /docs/concepts/wireguard

## Physical layer (cont. 1)

[xt-disco]: https://github.com/tailscale/tailscale/blob/main/disco/disco.go

[xt-noise]: http://www.noiseprotocol.org/noise.html

[xt-osi]: https://en.wikipedia.org/wiki/OSI_model

[xt-tap-tun]: https://en.wikipedia.org/wiki/TUN/TAP
