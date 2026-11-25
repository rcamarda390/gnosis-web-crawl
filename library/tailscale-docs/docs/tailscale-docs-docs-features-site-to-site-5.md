---
title: "Site-to-site networking: Step 5: Configure the other subnet devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/site-to-site.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Site-to-site networking: Step 5: Configure the other subnet devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-6.md
---

# Site-to-site networking

> Source: https://tailscale.com/docs/features/site-to-site.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Site-to-site networking: Step 5: Configure the other subnet devices.

## Step 5: Configure the other subnet devices

After configuring and approving the subnet router, make sure the devices in the subnet use the designated subnet router for the correct routes. The best way to configure the devices in the subnet depends on your infrastructure. For example, if the subnet devices already use the subnet router as the default gateway, you don't need to configure them because they will automatically use the subnet router for all traffic (unless a more specific route applies). If the subnet devices don't use the subnet router as the default gateway, you must configure them to use the subnet router for the correct routes.

For example, on Linux devices, you can use the [ip route command][xt-ip-route-command]. You don't need to configure the subnet devices if the subnet router you selected for the subnet is already the default gateway for the subnet.

```shell
ip route add <first-subnet-CIDR> via <first-subnet-router-IP-address>
ip route add <second-subnet-CIDR> via <second-subnet-router-IP-address>
```

> Note:
>
> The ip route commands do not persist after rebooting. You must run them again after each reboot. Depending on your setup, you can make the route settings persistent by adding them to your network manager or [netplan][xt-netplan] configuration. Alternatively, you can manage route settings with a DHCP server on your network.

If the subnet is in a cloud environment, such as [AWS][docs-install-aws], you can usually update the cloud provider's routing tables instead of configuring each device directly.

## Example scenario

The following sections demonstrate using two subnet routers to connect two subnets within a tailnet. The following table documents the example subnets and subnet routers.

| Subnet name | Subnet CIDR range | Subnet router IP address     |
| :-------------- | :-------------------- | :------------------------------- |
| Subnet A        | 192.0.2.0/24        | 192.0.2.2 (subnet router A)    |
| Subnet B        | 172.16.100.0/24     | 172.16.100.2 (subnet router A) |

To create a site-to-site connection between subnet A and subnet B, follow these steps:

1. Configure both subnet routers (subnet A at 192.0.2.2 and subnet B at 172.16.100.2):
   1. [Install the Tailscale client][docs-installation] on each subnet router.

   2. [Enable IP forwarding][ar-ip-address-forwarding].

   3. [Configure the Tailscale client][ar-subnet-router-configuration-options].

      For the 192.0.2.2 subnet router, use 192.0.2.0/24:

      ```shell
      tailscale up --advertise-routes=192.0.2.0/24 --snat-subnet-routes=false --accept-routes
      ```

      For the 172.16.100.2 subnet router, use 172.16.100.0/24:

      ```shell
      tailscale up --advertise-routes=172.16.100.0/24 --snat-subnet-routes=false --accept-routes
      ```

      > Warning:
      >
      > The --snat-subnet-routes flag only works if the operating system is Linux.

   4. Configure iptables to [clamp the MSS to the MTU][ar-clamp-the-mss-to-the-mtu].

2. [Approve the subnet routes][ar-approve-the-subnet-router].

3. [Configure the subnet devices][ar-configure-subnet-devices] by running the following commands on each device in the subnet (except the subnet router):
   1. For each device in the 192.0.2.0/24 subnet (except the subnet router), run the following commands:

      ```shell
      ip route add 100.64.0.0/10 via 192.0.2.2
      ip route add 172.16.100.0/24 via 192.0.2.2
      ```

   2. For each device in the 172.16.100.0/24 subnet (except the subnet router), run the following commands:
