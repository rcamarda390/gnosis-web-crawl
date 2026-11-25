---
title: "Using Tailscale with your firewall: Netskope"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/firewalls.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using Tailscale with your firewall: Netskope."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls-4.md
---

# Using Tailscale with your firewall

> Source: https://tailscale.com/docs/integrations/firewalls.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Tailscale with your firewall: Netskope.

## Netskope

In networks with Netskope, Tailscale devices will have difficulties making direct connections and often resort to using [relayed connections][docs-relayed-connections].

You can configure Netskope to ignore Tailscale and allow its traffic to bypass Netskope's filtering and cloud proxy. To do so:

1. [Create a Custom Certificate Pinned Application][xt-netskope-create-certificate-pinned-application] for your platforms in use with the following process names:

   | Platform                                            | Type | Process Names                                                      |
   | ------------------------------------------------------- | -------- | ---------------------------------------------------------------------- |
   | Android/ChromeOS                                        | Exact    | com.tailscale.ipn                                                    |
   | iOS                                                     | Exact    | io.tailscale.ipn.ios, io.tailscale.ipn.ios.network-extension       |
   | Linux                                                   | Exact    | tailscaled                                                           |
   | [macOS (from Mac App Store)][docs-mac-variant-appstore] | Exact    | io.tailscale.ipn.macos, io.tailscale.ipn.macos.network-extension   |
   | [macOS (standalone)][docs-mac-variant-standalone]       | Exact    | io.tailscale.ipn.macsys, io.tailscale.ipn.macsys.network-extension |
   | Windows                                                 | Exact    | tailscale-ipn.exe, tailscale.exe, tailscaled.exe                 |

2. [Add steering bypass exceptions][xt-netskope-add-steering-bypass] for the following criteria:

   | Criteria | Values                    |
   | ------------ | ----------------------------- |
   | Domains      | *.tailscale.com, *.ts.net |

## OPNsense and pfSense

In networks with OPNsense and pfSense firewalls, Tailscale devices will have difficulties making direct connections and often resort to using [relayed connections][docs-relayed-connections].

However, there are options to allow direct connections, such as NAT Port Mapping Protocol (NAT-PMP), static NAT port mapping, and Universal Plug and Play (UPnP). For more information, refer to the instructions for [pfSense][docs-pfsense-direct-connections] and [OPNsense][docs-install-opnsense-direct-connections].

You can also run Tailscale directly on these routers using a plugin for pfSense and the [FreeBSD Tailscale package for OPNsense][docs-install-opnsense].

## Palo Alto Networks

Using [Persistent Dynamic IP and Port][xt-paloalto-pdipp] in the NAT Policy translation type lets Tailscale to establish direct WireGuard connections through the firewall.

Palo Alto Networks interface for 'NAT Policy Rule'. The 'Translated Packet' tab is displayed. 'Translation Type' is set to 'Persistent Dynamic IP and Port'.

Persistent Dynamic IP support is available in PAN-OS 11.1.1 and later. There is a separate topic for [Palo Alto Networks firewalls][docs-firewall-palo-alto-networks] covering more detail and several additional options.

## Sophos

In networks with Sophos security gateways, the default firewall settings work well for Tailscale connectivity. It chooses a random port for the very first mapping, then uses that same port for all subsequent flows using the same source port. This lets Tailscale at the other end to know what port it should use for sending traffic.

To confirm this, use the [Tailscale CLI][docs-cli] command [tailscale netcheck][docs-cli-netcheck] to ensure that MappingVariesByDestIP: false is the relevant point.

Sophos interface for 'Rules and policies'. The 'NAT rules' panel is displayed. A 'NAT Default Network' is listed.
