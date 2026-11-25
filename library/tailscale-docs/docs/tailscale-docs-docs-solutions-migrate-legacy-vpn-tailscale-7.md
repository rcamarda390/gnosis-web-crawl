---
title: "Migrate from a legacy VPN to Tailscale: Configure DNS settings"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Configure DNS settings."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-8.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Configure DNS settings.

## Configure DNS settings

If your legacy VPN configuration requires clients to use specific DNS servers, configure your tailnet to do the same. By default, your tailnet has [MagicDNS][docs-magicdns] enabled, which means that your tailnet automatically registers DNS names for devices in your network. You only need to add other DNS servers if you want to use global nameservers or restricted nameservers (known as split DNS).

1. Open the [DNS](https://console.tailscale.com/admin/dns) page in the Tailscale admin console.
2. In the Nameservers section, select Add nameserver and then add any public DNS servers, as well as custom DNS servers, that you want to use.
3. Also in the [DNS](https://console.tailscale.com/admin/dns) page in the Tailscale admin console, add any search domains. Search domains provide a convenient way for users to access local network resources without having to specify the full domain path every time they connect to a resource. You can specify a list of domain suffixes that are automatically appended to any domain name that is not a fully qualified domain name (FQDN).

Now when users in your tailnet browse the internet or perform other network communication, their DNS queries resolve to the hosts as configured by your DNS settings.

## Conclusion

You created a Tailscale network and installed the Tailscale client on two devices. You ensured that the two devices can connect to each other. You also used the Tailscale admin console to manage users, devices, and access control (among other tasks not yet shown). And if your legacy VPN configuration used specific DNS servers, you configured Tailscale to use the same DNS servers.

Continue on to discover more about Tailscale networking features and how to configure them in your tailnet.

## Further exploration

Explore Tailscale features that let you customize network traffic routes, use SSH to securely connect to devices, and manage users and devices. Also discover features that let you enable HTTPS for your devices, as well as monitor your tailnet configuration and network traffic flow.

## Access devices where you can't install the Tailscale client

Tailscale works best when you install the Tailscale client on every device in your organization. This enforces end-to-end traffic encryption without additional configuration.

However, there are situations where you can't or don't want to install the Tailscale client on each device. For example, some devices, like printers, might not allow installing the Tailscale client. Additionally, installing the Tailscale client on every device might not make sense. This is true when connecting many devices, like an entire virtual private cloud (VPC), or gradually deploying Tailscale to a legacy network. In these cases, you can set up a [subnet router][docs-subnets] to access these devices from your tailnet. Subnet routers act as a gateway, relaying traffic from your tailnet to a physical subnet. For OS-specific instructions for setting up and using a subnet router, refer to [Set up a subnet router][docs-subnets-setup].

When you set up a subnet router, use the same Classless Inter-domain Routing (CIDR) values that you used in your legacy VPN.

When you add [access rules for the advertised subnet routes][docs-subnets-linux-access-rules], in Tailscale you grant access to the routes themselves (such as 192.0.2.0/24). This is different from some VPNs, which grant routing access to a device, not to the routes that the device provides.

When you set up a device to serve as a subnet router, you need to [enable the subnet routes in the admin console][docs-subnets-enable-admin-console] unless you have set up [auto approvers][docs-acl-syntax-autoapprovers]. Use auto approvers so that when a device authenticated by a user that has access for the specified routes (as configured in the [autoApprovers][docs-acl-syntax-autoapprovers] section of your tailnet policy file), the device automatically has subnet routes approval.
