---
title: "Site-to-site networking: Step 2: Configure the subnet router (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/site-to-site.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Site-to-site networking: Step 2: Configure the subnet router (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-3.md
---

# Site-to-site networking

> Source: https://tailscale.com/docs/features/site-to-site.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Site-to-site networking: Step 2: Configure the subnet router (cont. 1).

## Step 2: Configure the subnet router (cont. 1)

| Configuration option                          | CLI flag                              | Description                                                                                                                                                                                                                                                                                                                                                                                                                     |
| :------------------------------------------------ | :---------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Advertise subnet routes                           | --advertise-routes=<CIDR>               | The --advertise-routes flag specifies a CIDR range of the IP addresses to be exposed to the tailnet. Access to those addresses is controlled by Tailscale access control policies.                                                                                                                                                                                                                                                |

## Step 2: Configure the subnet router (cont. 2)

| Configuration option                          | CLI flag                              | Description                                                                                                                                                                                                                                                                                                                                                                                                                     |
| :------------------------------------------------ | :---------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Disable source network address translation (SNAT) | --snat-subnet-routes=false (Linux only) | The --snat-subnet-routes=false flag disables source NAT (SNAT). By default, a device behind a subnet router sees traffic as originating from the subnet router. This reduces routing complexity but prevents traversing multiple networks. By disabling source NAT, the end device sees the IP address of the originating device as the source, which might be a Tailscale IP address or an address behind another subnet router. |
