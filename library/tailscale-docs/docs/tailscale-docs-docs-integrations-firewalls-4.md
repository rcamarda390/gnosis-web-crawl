---
title: "Using Tailscale with your firewall: UniFi Gateways"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/firewalls.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using Tailscale with your firewall: UniFi Gateways."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls-3.md
---

# Using Tailscale with your firewall

> Source: https://tailscale.com/docs/integrations/firewalls.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Tailscale with your firewall: UniFi Gateways.

## UniFi Gateways

If you have a UniFi security gateway with threat detection enabled, make sure to allow peer-to-peer traffic for the nodes in your tailnet.

In UniFi Network version 9.0.107 and earlier, select to Settings, Firewall & Security, Edit threat categories, and uncheck P2P.

In UniFi Network version 9.0.108 and later, select to Network, Security, Protection, Peer to Peer and Dark Web, and uncheck P2P.

UniFi Network interface showing the Peer to Peer and Dark Web settings page with the P2P box unchecked.

## Only allow traffic over Tailscale

You can also use a firewall to restrict traffic in your network to require the use of Tailscale. For example, refer to instructions on [using ufw to lock down an Ubuntu server][docs-secure-server-ubuntu].

[ar-cisco]: #cisco

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[co-contact-support]: /contact/support

[docs-access-control]: /docs/features/access-control

[docs-cli]: /docs/reference/tailscale-cli

[docs-cli-netcheck]: /docs/reference/tailscale-cli#netcheck

[docs-cli-status]: /docs/reference/tailscale-cli#status

[docs-connection-types]: /docs/reference/connection-types

[docs-derp-servers]: /docs/reference/derp-servers

[docs-disable-magicdns]: /docs/features/magicdns#disabling-magicdns

[docs-firewall-palo-alto-networks]: /docs/integrations/firewalls/palo-alto-firewall

[docs-firewall-ports]: /docs/reference/faq/firewall-ports

[docs-grants]: /docs/features/access-control/grants

[docs-install-opnsense]: /docs/install/opnsense

[docs-install-opnsense-direct-connections]: /docs/install/opnsense#direct-connections-for-lan-clients

[docs-mac-variant-appstore]: /docs/concepts/macos-variants#mac-app-store-variant

[docs-mac-variant-standalone]: /docs/concepts/macos-variants#standalone-variant

[docs-override-dns-servers]: /docs/reference/dns-in-tailscale#override-dns-servers

[docs-peer-relays]: /docs/features/peer-relay

[docs-pfsense-direct-connections]: /docs/integrations/firewalls/pfsense#direct-connections-for-lan-clients

[docs-policy-syntax-network-policy-options]: /docs/reference/syntax/policy-file#network-policy-options

[docs-quad100]: /docs/reference/quad100

[docs-relayed-connections]: /docs/reference/connection-types#relayed-connections

[docs-secure-server-ubuntu]: /docs/how-to/secure-ubuntu-server-with-ufw

[docs-system-policy-dns-settings]: /docs/features/tailscale-system-policies#set-whether-the-device-uses-tailscale-dns-settings

## Only allow traffic over Tailscale (cont. 1)

[xt-barracuda-cloudgen]: https://campus.barracuda.com/product/cloudgenfirewall/doc/95258827/general-firewall-configuration/?sl=AX5zwzvyOBUvMAhoTe4U&so=2

[xt-fortiguard-tailscale]: https://fortiguard.fortinet.com/appcontrol/51457

[xt-gh-tailscale-issue-1872]: https://github.com/tailscale/tailscale/issues/1872

[xt-netskope-add-steering-bypass]: https://docs.netskope.com/en/add-bypasses-in-netskope

[xt-netskope-create-certificate-pinned-application]: https://docs.netskope.com/en/creating-a-custom-certificate-pinned-application

[xt-paloalto-pdipp]: https://docs.paloaltonetworks.com/pan-os/10-1/pan-os-new-features/networking-features/persistent-nat-for-dipp
