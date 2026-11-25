---
title: "MagicDNS: Removing the beta.tailscale.net nameserver"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/magicdns.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MagicDNS: Removing the beta.tailscale.net nameserver."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-magicdns.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-magicdns-2.md
---

# MagicDNS

> Source: https://tailscale.com/docs/features/magicdns.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MagicDNS: Removing the beta.tailscale.net nameserver.

## Removing the beta.tailscale.net nameserver

Support for the legacy *.beta.tailscale.net nameserver ended on September 13, 2024. If you haven't already, migrate your tailnet to use the [tailnet DNS name][docs-tailnet-name-tailnet-dns] format nameserver. If you are no longer using the beta.tailscale.net nameserver, you can delete it. Once deleted, you cannot recover it.

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to remove the beta.tailscale.net nameserver.

1. Open the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
2. Under Nameservers, look for the nameserver whose name ends in .beta.tailscale.net, for example, yak-bebop.beta.tailscale.net. (If you don't find a .beta.tailscale.net nameserver, there is nothing to delete.)
3. Select the  menu and then select Delete.
4. Confirm that you want to delete the beta.tailscale.net nameserver and then select Delete.

[ar-fqnd-vs-machine-name]: #fully-qualified-domain-names-vs-machine-names

[docs-dns-using-settings]: /docs/reference/dns-in-tailscale#tailscale-dns-settings

[docs-machine-names-renaming-a-machine]: /docs/concepts/machine-names#renaming-a-machine

[docs-machine-names]: /docs/concepts/machine-names

[docs-sharing]: /docs/features/sharing

[docs-tailnet-name-tailnet-dns]: /docs/concepts/tailnet-name#tailnet-dns-name

[docs-tailnet-name]: /docs/concepts/tailnet-name
