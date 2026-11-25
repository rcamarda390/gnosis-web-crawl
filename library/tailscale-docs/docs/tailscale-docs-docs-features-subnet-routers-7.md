---
title: "Subnet routers: Disable SNAT"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers: Disable SNAT."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-8.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers: Disable SNAT.

## Disable SNAT

Source Network Address Translation (SNAT) affects how source IP addresses appear to devices in different parts of your network. By default, Tailscale performs SNAT on traffic passing through subnet routers, but this behavior can be modified when necessary.

By default, when you advertise subnet routes, Tailscale uses source network address translation (SNAT) (also called masquerading). You can disable SNAT by using the --snat-subnet-routes=false flag (Linux only) with the [tailscale up][docs-tailscale-up] command. Disabling SNAT preserves the source IP addresses of the hosts behind the subnet router.

```shell
tailscale up --snat-subnet-routes=false
```

> Warning:
>
> The --snat-subnet-routes flag only works with Linux subnet routers.

When you disable source NAT on a subnet router, devices behind it can access the Tailscale IP addresses of devices they connect to but don't automatically know how to route traffic back to those Tailscale IP addresses. To fix this, you must add a return route that tells the devices to send all Tailscale traffic through your subnet router. You can configure this route in one of three places:

* On the device's operating system
* In your VPC settings
* Through your DHCP server

The route should include:

* Network: 100.64.0.0/10 (the Tailscale IP address range, which includes [reserved IP addresses][docs-reserved-ip-addresses])
* Next hop or gateway: The LAN IP address of your subnet router

> Warning:
>
> [Currently][xt-gh-tailscale-issue-18725] setting --snat-subnet-routes=false on a node that's acting as both a subnet router and exit node can result in upstream drops. The recommended workaround for this is to separate the role of the subnet router and the exit node between two nodes if the subnet router must have SNAT disabled.

## Expired device keys

\[Missing snippet: expired\_device\_keys\_fail\_close.mdx]

[ar-add-access-rules]: #add-access-rules-for-the-advertised-subnet-routes

[ar-connect]: #connect-to-tailscale-as-a-subnet-router

[ar-disable-snat]: #disable-snat

[ar-enable-subnet-routes]: #enable-subnet-routes-from-the-admin-console

[ar-install-tailscale-client]: #install-the-tailscale-client

[ar-route-dns-lookups-to-an-internal-dns-server]: #route-dns-lookups-to-an-internal-dns-server

[ar-set-up-high-availability]: #set-up-high-availability

[ar-use-overlapping-routes]: #use-overlapping-routes-with-different-prefix-lengths

[ar-use-subnet-routes]: #use-your-subnet-routes-from-other-devices

[ar-verify-connection]: #verify-your-connection

[co-download-android]: /download/android

[co-download-linux]: /download/linux

[co-download-mac]: /download/mac

[co-pricing]: /pricing

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-access-control]: /docs/features/access-control

[docs-policy-syntax-acls]: /docs/reference/syntax/policy-file#acls

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-acls]: /docs/features/access-control/acls

[docs-appletv-advertise-subnet-router]: /docs/install/appletv#advertise-apple-tv-as-a-subnet-router

[docs-appletv-install-tailscale-on-tvos]: /docs/install/appletv#install-tailscale-on-tvos

[docs-cli-macos]: /docs/reference/tailscale-cli?tab=macos

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-high-availability]: /docs/how-to/set-up-high-availability

[docs-install-aws]: /docs/install/cloud/aws

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-macos-variants]: /docs/concepts/macos-variants

[docs-quick-start-subnets]: /docs/features/subnet-routers/how-to/setup

[docs-site-to-site]: /docs/features/site-to-site

[docs-tags-key-expiry]: /docs/features/tags#key-expiry
