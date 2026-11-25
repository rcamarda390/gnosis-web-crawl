---
title: "Tailscale ping message types: Peer API"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/ping-types.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale ping message types: Peer API."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ping-types.md
---

# Tailscale ping message types

> Source: https://tailscale.com/docs/reference/ping-types.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale ping message types: Peer API.

## Peer API

Peer API ping tests the HTTP-based peer API connectivity between tailnet devices. It's useful when troubleshooting Tailscale features like [Serve][docs-serve], [Taildrive][docs-taildrive], and [Taildrop][docs-taildrop].

To send a peer API ping message, use the --peerapi flag with the [tailscale ping][docs-cli-ping] command.

```shell
tailscale ping --peerapi device-name
hit peerapi of 100.100.100.123 (device-name.corp.ts.net.) at http://100.100.100.123:12345 in 20ms
```

[bl-how-nat-traversal-works]: /blog/how-tailscale-works

[docs-cli]: /docs/reference/tailscale-cli

[docs-cli-ping]: /docs/reference/tailscale-cli#ping

[docs-connection-types]: /docs/reference/connection-types

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-peer-relay]: /docs/features/peer-relay

[docs-serve]: /docs/features/tailscale-serve

[docs-taildrive]: /docs/features/taildrive

[docs-taildrop]: /docs/features/taildrop

[docs-tailnet]: /docs/concepts/tailnet

[docs-troubleshoot-connectivity]: /docs/reference/troubleshooting/connectivity

[docs-wireguard]: /docs/concepts/wireguard

[xt-rfc-792]: https://www.rfc-editor.org/rfc/rfc792.html
