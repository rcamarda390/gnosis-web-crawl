---
title: "Site-to-site networking: Step 2: Configure the subnet router (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/site-to-site.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Site-to-site networking: Step 2: Configure the subnet router (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-4.md
---

# Site-to-site networking

> Source: https://tailscale.com/docs/features/site-to-site.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Site-to-site networking: Step 2: Configure the subnet router (cont. 3).

## Step 2: Configure the subnet router (cont. 3)

| Configuration option                          | CLI flag                              | Description                                                                                                                                                                                                                                                                                                                                                                                                                     |
| :------------------------------------------------ | :---------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Accept routes                                     | --accept-routes                         | The --accept-routes flag accepts the advertised routes of all other subnet routers in the tailnet.                                                                                                                                                                                                                                                                                                                                |

\[Missing snippet: WarningAcceptRoutesHA.mdx]

#### Clamp the MSS to the MTU

You should also clamp the [maximum segment size (MSS)][xt-wiki-mss] to the [maximum transmission unit (MTU)][xt-wiki-mtu]. You can do this using [iptables][xt-wiki-iptables]. The following command updates the Tailscale network interface (tailscale0) to clamp MSS to MTU.

## Step 2: Configure the subnet router (cont. 4)

```shell
iptables -t mangle -A FORWARD -o tailscale0 -p tcp -m tcp \
--tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu
```

## Step 3: Approve the subnet router

After selecting and configuring the subnet router, you must approve it from the Machines page of the admin console. If you used an [auto approver][docs-policy-syntax-autoapprovers] policy in the tailnet policy file for the device, you don't need to approve the subnet router manually.

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.
2. Locate the subnet router devices by locating the Subnets badge or using the [property:subnet](https://console.tailscale.com/admin/machines?q=property%3Asubnet) filter.
3. For each subnet router:
   1. Select the  menu > Edit route settings.
   2. Approve the device.

> Note:
>
> You might prefer to [disable key expiry][docs-key-expiry] on your subnet routers to avoid having to periodically reauthenticate. If you are using [tags][docs-tags], [key expiry is disabled by default][docs-tags-key-expiry].
