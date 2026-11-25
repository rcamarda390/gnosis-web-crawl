---
title: "Using Tailscale with your firewall: Barracuda"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/firewalls.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using Tailscale with your firewall: Barracuda."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-firewalls-3.md
---

# Using Tailscale with your firewall

> Source: https://tailscale.com/docs/integrations/firewalls.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Tailscale with your firewall: Barracuda.

## Barracuda

In networks with Barracuda firewalls, Tailscale devices will have difficulties making direct connections, and often resort to DERP relays.

To help Tailscale make direct connections, modify the maximum number of UDP sessions that a Barracuda firewall permits, making it easier for multiple Tailscale clients to connect, without competing with each other for UDP ports. To modify this, increase the ["Max UDP" parameter][xt-barracuda-cloudgen] in your firewall configuration.

You can also consider [opening a firewall port][docs-firewall-ports] or setting up a [Tailscale Peer Relay server][docs-peer-relays] in your tailnet.

## Check Point

In networks with Check Point firewalls, Tailscale devices should be able to establish direct connections by default.

## Cisco

In networks with Cisco firewalls, Tailscale devices will have difficulties making direct connections, and often resort to DERP relays.

To help Tailscale make direct connections, consider [opening a firewall port][docs-firewall-ports].

#### Cisco Umbrella Endpoint Security

If you are using Cisco Umbrella Endpoint Security, then [the above][ar-cisco] will not work to establish direct connections, and your traffic will always resort to DERP relays.

#### Cisco Umbrella DNS Filtering

For DNS filtering using Cisco Umbrella (formerly OpenDNS), Umbrella/OpenDNS will override DNS settings set by Tailscale without additional configuration. To configure the two together:

1. Configure Umbrella/OpenDNS to send *.<your-tailnet-name>.ts.net queries to 100.100.100.100. [100.100.100.100 or Quad100][docs-quad100] is a special Tailscale IP address in your Tailscale network (known as a tailnet) that provides essential local services including a DNS resolver.
2. [Disable MagicDNS][docs-disable-magicdns] in the Tailscale admin console.
3. Disable [Override DNS servers][docs-override-dns-servers] in the Tailscale admin console and on end-user clients with [an MDM system policy][docs-system-policy-dns-settings].

This configures clients to continue to use Umbrella for all DNS queries, while configuring Umbrella to use Tailscale's Quad100 DNS resolver for tailnet-specific queries.

## Fortinet

In networks with Fortinet firewalls, Tailscale devices will have difficulties making direct connections, and often resort to DERP relays. This issue might not be present at a smaller scale, with issues occurring once more than 5 individuals are using Tailscale behind the same firewall.

To allow direct connections, in the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console, include an option in your [tailnet policy file][docs-access-control] to [randomizeClientPort][docs-policy-syntax-network-policy-options]. This makes devices use a random port for WireGuard rather than the default static port 41641.

```json
{
  // Tailnet policy file settings and other configurations
  "randomizeClientPort": true
}
```

If you are using FortiGate application control rules with certain configurations, your firewall will intercept HTTPS connections to the Tailscale control plane, and nodes in your network will be unable to connect to Tailscale. If this happens, a certificate verification error similar to the one below will display in the Tailscale client UI and in the output of the Tailscale CLI [tailscale status][docs-cli-status] command:

```shell
fetch control key: Get "https://controlplane.tailscale.com/key?v=123": x509: "controlplane.tailscale.com" certificate is not trusted
```

To address the issue, go to the FortiOS admin console from a browser, select Security Profiles, then Application Control. Disable or reduce the scope of any security profiles that perform SSL inspection. In particular, verify that you are not using any default rules that block traffic belonging to the Proxy category or match against the [Tailscale application defined in FortiGuard][xt-fortiguard-tailscale]. This is currently the only known workaround.
