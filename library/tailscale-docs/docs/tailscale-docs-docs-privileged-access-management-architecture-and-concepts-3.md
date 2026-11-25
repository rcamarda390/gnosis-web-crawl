---
title: "Tailscale PAM architecture and core concepts: Browser client"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/architecture-and-concepts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM architecture and core concepts: Browser client."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-architecture-and-concepts.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-architecture-and-concepts-2.md
---

# Tailscale PAM architecture and core concepts

> Source: https://tailscale.com/docs/privileged-access-management/architecture-and-concepts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM architecture and core concepts: Browser client.

## Browser client

The Tailscale PAM [Border0 web client](https://my.tailscale.com) provides users with secure access to services without installing the native Tailscale client on their desktop. The browser client is built on [WebAssembly][xt-webassembly] (Wasm). This clientless browser access provides quick and seamless access to your services.

The key benefits of the browser client include:

* No installation required: Access your resources directly from the browser.
* User-friendly resource discovery: A visual and intuitive interface helps users determine what they have access to.
* Web-based access to critical services: Use SSH, databases (MySQL/Postgres), and even RDP directly in the browser.
* End-to-end encryption: With Wasm-powered VPN technology, the browser client runs entirely in the browser, ensuring that connections remain fully encrypted and secure.

Users can connect to their infrastructure instantly, without requiring complex setup.

[co-download]: /download

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-user-roles-admin]: /docs/reference/user-roles#admin

[docs-user-roles-auditor]: /docs/reference/user-roles#auditor

[docs-user-roles-billing-admin]: /docs/reference/user-roles#billing-admin

[docs-user-roles-it-admin]: /docs/reference/user-roles#it-admin

[docs-user-roles-member]: /docs/reference/user-roles#member

[docs-user-roles-network-admin]: /docs/reference/user-roles#network-admin

[docs-user-roles-owner]: /docs/reference/user-roles#owner

[docs-user-roles]: /docs/reference/user-roles

[xt-webassembly]: https://webassembly.org

[xt-wireguard]: https://wireguard.com
