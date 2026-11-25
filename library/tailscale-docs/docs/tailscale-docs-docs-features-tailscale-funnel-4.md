---
title: "Tailscale Funnel: DNS propagation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-funnel.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Funnel: DNS propagation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel-3.md
---

# Tailscale Funnel

> Source: https://tailscale.com/docs/features/tailscale-funnel.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Funnel: DNS propagation.

## DNS propagation

Public DNS records can take up to 10 minutes to show up for your tailnet domain. This delay might prevent someone from using a Funnel URL until the public DNS records are updated.

[ar-access-controls]: #access-controls

[ar-creating-funnel]: #creating-and-sharing-the-funnel-url

[ar-dns]: #dns-propagation

[ar-establishing-encrypted-proxy]: #establishing-an-encrypted-proxy

[ar-funnel-node-attribute]: #funnel-node-attribute

[ar-get-started]: #get-started-with-funnel

[ar-how-funnel-works]: #how-funnel-works

[ar-https]: #https-certificates

[ar-resolving-funnel-url]: #resolving-the-funnel-url-to-an-ip-address

[ar-serving-shared-resource]: #serving-the-shared-resource-through-the-proxy

[ar-troubleshoot-funnel]: #troubleshooting

[docs-cli-status]: /docs/reference/tailscale-cli#status

[docs-cli]: /docs/reference/tailscale-cli

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-funnel-examples]: /docs/reference/examples/funnel

[docs-funnel-vs-sharing]: /docs/reference/funnel-vs-sharing

[docs-macos-variants]: /docs/concepts/macos-variants

[docs-magicdns]: /docs/features/magicdns

[docs-node-attribute]: /docs/reference/syntax/policy-file#node-attributes

[docs-policy-syntax-autogroups]: /docs/reference/syntax/policy-file#autogroups

[docs-serve]: /docs/features/tailscale-serve

[docs-tailnet-name]: /docs/concepts/tailnet-name

[docs-tailscale-funnel-disable-funnel]: /docs/reference/tailscale-cli/funnel#turn-tailscale-funnel-off

[docs-tailscale-funnel-flags]: /docs/reference/tailscale-cli/funnel#funnel-command-flags

[docs-tailscale-funnel-proxy-protocol]: /docs/reference/tailscale-cli/funnel#use-the-proxy-protocol

[docs-tailscale-funnel-reset-funnel]: /docs/reference/tailscale-cli/funnel#reset-tailscale-funnel

[docs-tailscale-funnel-tcp-forwarder]: /docs/reference/tailscale-cli/funnel#use-a-tcp-forwarder

[docs-tailscale-funnel]: /docs/reference/tailscale-cli/funnel

## DNS propagation (cont. 1)

[xt-letsencrypt-rate-limits]: https://letsencrypt.org/docs/rate-limits/

[xt-wiki-tls]: https://en.wikipedia.org/wiki/Transport_Layer_Security
