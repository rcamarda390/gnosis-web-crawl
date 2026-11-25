---
title: "How app connectors work: How it works (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/app-connectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How app connectors work: How it works (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-app-connectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-app-connectors-3.md
---

# How app connectors work

> Source: https://tailscale.com/docs/features/app-connectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How app connectors work: How it works (cont. 1).

## How it works (cont. 1)

1. A device with the designated tagging accesses an application.
2. The request is passed to the device designated as the app connector.
3. The app connector routes the traffic to the application by egressing to the IP addresses advertised by the application domains.
4. (Optional) The application verifies that the request is coming from the app connector's public IP address.
5. Traffic from the application is routed back through the app connector and then passed along to the user device in the tailnet.

## DNS discovery mechanism

App connectors use the PeerAPI to perform DNS discovery through DoH (DNS over HTTPS):

1. Access requirement: Client devices must have access to the app connector tag for it to appear as a peer.
2. DNS resolution: App connectors use DoH to resolve configured domains to IP addresses.
3. Route advertisement: Discovered IP addresses are automatically advertised as routes to the tailnet.

Minimal access (such as ICMP) is enough to enable peer discovery. Full application access is not required.

## Considerations

* If a user is not connected to the tailnet, they will still have access to the application unless IP allowlisting is configured in the [application settings][docs-app-connectors-setup-apps]. If you set up IP allowlisting, you can also enforce system policy settings such as [AlwaysOn.Enabled][docs-mdm-keys-always-on] to make sure that devices are always connected to the tailnet.
* If a user disables the [accept routes][docs-client-preferences-accept-routes] option on their Tailscale client, their device will not route through the app connectors. You can use the [UseTailscaleSubnets][docs-mdm-keys-tailscale-subnets] system policy to prevent users from disabling this setting.
* Linux devices in a tailnet do not accept routes by default. Make sure to use the Tailscale CLI command [tailscale set --accept-routes=true][docs-client-preferences-accept-routes] on all the Linux devices that require access to the app connectors, if not previously set.
* When manually configuring an application, the provider often uses multiple domains. You must add all of these domains to your app connector configuration. Refer to the GitHub [V2Fly project][xt-gh-domain-list-community] for a curated list of known applications and the corresponding domains for each one.
* If multiple Fully Qualified Domain Names (FQDNs) share an IP address and one of those FQDNs is an app connector target, connections to all FQDNs sharing the resolved IPs will be routed through the app connector. This is because once an app connector resolves an IP address, it will route traffic to that IP through the connector—regardless of how it was resolved or even if the IP address was used instead of a DNS name.
* Multiple app connector devices for a single app connector are recommended for optimal performance and reliability.
* If an app connector becomes unavailable while in use, and no other app connectors are available, resolution to the domain will begin to fail until the app connector is back online.

## Considerations (cont. 1)

* If you manage your tailnet policy file using an external provider like [Terraform][docs-terraform-provider] or [GitOps][docs-gitops], any changes you make to app connectors in the admin console will be overwritten during the next sync. Make sure to manage app connectors through your external provider.
