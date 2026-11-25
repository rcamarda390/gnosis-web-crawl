---
title: "Access your virtual private cloud (VPC)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/connect-vpc.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access your virtual private cloud (VPC)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-connect-vpc-2.md
---

# Access your virtual private cloud (VPC)

> Source: https://tailscale.com/docs/how-to/connect-vpc.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access your virtual private cloud (VPC).

Last validated Jan 5, 2026

> Note:
>
> This topic is a quick guide for setting up a Linux [subnet router][docs-subnets] to access your virtual private cloud (VPC). You can also set up a subnet router on [Windows][docs-subnets-config-windows] or [macOS][docs-subnets-config-macos]. For more information, refer to [Connect to an AWS VPC using subnet routes][docs-install-aws].

## Prerequisites

* You need a [Tailscale account][docs-install].
* You need a Linux VM. The following topics provide details for setting up a Linux VM using common cloud providers:
  * [Create a Linux VM on Azure][xt-azure-vm].
  * [Create a Linux VM on AWS][xt-aws-ec2-get-started].
  * [Create a Linux VM on GCP][xt-google-linux-vm-create].
* You need [Tailscale installed on your Linux VM][docs-install-linux].
* You need [Tailscale installed on your local machine][co-download].

## Create a Tailscale subnet router

1. Start by jotting down the IP address of the private resources you want to access and determine the Classless Inter-Domain Routing (CIDR) notation that represents the subnet boundaries for those resources.
   For example, if you have a VM at 10.0.0.3 and another at 10.0.1.4, you might consider using CIDR notations 10.0.0.0/24 and 10.0.1.0/24 to represent these subnets

   Cloud providers may also provide CIDR address spaces for your VPCs which you can just use out of the box. For example, here is a screenshot for AWS:

The AWS VPC page listing available VPCs. Highlighting an IPv4 CIDR range.

   This is a screenshot for Azure:

The Azure virtual network page with the details for a virtual network. Highlighting the IPv4 CIDR range.

2. Start by accessing your VM to start configuring your subnet router.

   > Note:
   >
   > This will most likely be the cloud-provided SSH mechanism and may require you to temporarily open up port 22 on that VM to your corporate network or the internet.

3. In a terminal window, run the following command to check if you have sysctl.d on your system:

   ```shell
   ls /etc | grep sysctl.d
   ```

4. If the command returns an output, it means sysctl.d is on your system, so you can run the following commands to set up IP forwarding on your router:

   \[Missing snippet: EnableIPForwarding.mdx]

5. If you have firewalld installed on your VM instance, you should also allow masquerading for your subnet router to work:

   ```shell
   firewall-cmd --permanent --add-masquerade
   ```

   If this command return an error that means you do not have firewalld installed and can skip to the next step.

6. Finally, run the [tailscale set][docs-cli-set] command to start advertising routes to your subnet (the routes you recorded in step 1):

   ```shell
   sudo tailscale set --advertise-routes=<subnet range 1>,<subnet range 2>,...
   ```
