---
title: "Subnet routers: Add access rules for the advertised subnet routes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers: Add access rules for the advertised subnet routes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-6.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers: Add access rules for the advertised subnet routes.

## Add access rules for the advertised subnet routes

Access controls determine which devices and users can access resources through your subnet router. Properly configured access rules are essential for maintaining security while enabling the connectivity you need.

> Note:
>
> Access rules control which traffic is permitted, while route approval controls which routes are injected into client routing tables. These are separate mechanisms. For a complete explanation, refer to the [route injection reference][docs-route-injection].

> Tip:
>
> You can skip this step if you already have rules that allow access to your advertised subnet routes.

1. Open the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console to update your [tailnet policy file][docs-acls].
2. Create an [access rule][docs-policy-syntax-acls] that lets access to the advertised subnet.

The following example tailnet policy configuration ensures members of group:dev can access devices in the subnets 192.0.2.0/24, 198.51.100.0/24 and 2001:db8::/32, and ensures the subnet 192.0.2.0/24 can access the subnet 198.51.100.0/24 and vice versa, *if [subnet route masquerading][docs-troubleshooting-disable-route-masquerading] is disabled*.

```json
{
  "groups": {
    "group:dev": ["alice@example.com", "bob@example.com"]
  },
  "grants": [
    {
      "src": ["group:dev","192.0.2.0/24", "198.51.100.0/24"],
      "dst": ["192.0.2.0/24", "198.51.100.0/24", "2001:db8::/32"],
      "ip": ["*:*"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

## Verify your connection

Verification ensures that your subnet router is properly configured and functioning as expected. This step confirms that your tailnet devices can communicate with the subnet router before attempting to access resources behind it.

Check that you can ping the Tailscale IP address of your new subnet routers from a tailnet device (such as a Linux, macOS, or Windows device). You can find the Tailscale IP in the [admin console](https://console.tailscale.com/admin) or by running the following command on the subnet router.

```shell
tailscale ip -4
```

## Use your subnet routes from other devices

Once your subnet router is configured and verified, you need to ensure that other devices in your tailnet can discover and use the new routes. This process varies slightly by operating system.

Android, iOS, macOS, tvOS, and Windows automatically pick up your new subnet routes.

By default, Linux devices only discover [Tailscale IP addresses][docs-100.x-addresses]. To enable automatic discovery of new subnet routes on Linux devices, use the --accept-routes flag:

```shell
sudo tailscale set --accept-routes
```

## Update subnet routes

Network requirements evolve over time, and you may need to modify the subnet routes advertised by your subnet router. This process involves updating the route advertisements and ensuring that the changes are properly approved and accessible.

To update subnet routes:

1. [Connect to Tailscale as a subnet router][ar-connect].
2. [Enable subnet routes from the admin console][ar-enable-subnet-routes].
3. [Add access rules for advertised subnet routes][ar-add-access-rules].
4. [Verify your connection][ar-verify-connection].
5. [Use your subnet routes from other devices][ar-use-subnet-routes].

You can exclude any routes to prevent the subnet router from advertising them.

## Use advanced subnet routing

After you set up a subnet router, you might consider:

* [Route DNS lookups to an internal DNS server][ar-route-dns-lookups-to-an-internal-dns-server].
* [Set up high availability for subnet routers][ar-set-up-high-availability].
* [Use overlapping routes with different prefix lengths][ar-use-overlapping-routes] for granular routing control.
* Connect two or more subnets using [site-to-site][docs-site-to-site] networking.
* [Disable source NAT (SNAT)][ar-disable-snat].
