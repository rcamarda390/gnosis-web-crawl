---
title: "Access your virtual private cloud (VPC): Create a Tailscale subnet router (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/connect-vpc.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access your virtual private cloud (VPC): Create a Tailscale subnet router (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-connect-vpc.md
---

# Access your virtual private cloud (VPC)

> Source: https://tailscale.com/docs/how-to/connect-vpc.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access your virtual private cloud (VPC): Create a Tailscale subnet router (cont. 1).

## Create a Tailscale subnet router (cont. 1)

   Running this step will cause the VM to authenticate with Tailscale. You will be asked to login with your credentials and add the device to your tailnet. Here's an example of running the command with the subnet ranges we used in step 1:

   ```shell
   sudo tailscale set --advertise-routes=10.0.0.0/24,10.0.1.0/24
   ```

7. Open the [Access controls](https://console.tailscale.com/admin/acls) page of the Tailscale admin console and add the following lines to your tailnet policy file to allow connectivity through your subnet:

   ```json
   "grants": [
     {
       "src": ["john.doe@example.com"],
       "dst": ["<subnet-range-1>/24", "<subnet-range-2>/24"],
       "ip": ["*"]
     }
   ]
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

   This lets the designated subnets be reachable by you and to the ports that you designate in the rule. Here's an example of a rule based on subnets in step 1 which grants access to all ports in the subnet range to the user john.doe@example.com:

   ```json
   "grants": [
     {
       "src": ["john.doe@example.com"],
       "dst": ["10.0.0.0/24", "10.0.1.0/24"],
       "ip": ["*"]
     }
   ]
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

8. If you are using a Linux-based local machine (not your subnet router) to connect, you need to run the [tailscale set][docs-cli-set] command to accept the advertised routes. If you are not using a Linux-based local machine, you can skip this step.

   ```shell
   sudo tailscale set --accept-routes
   ```

## Use the subnet router

1. From step 1 in [Create a Tailscale subnet router][ar-create-a-tailscale-subnet-router], find the private IP addresses for the resources or machine that you are trying to reach.
2. On your local machine, in a terminal window, ping those private IPs.

   ```shell
   ping <your private vm ip address>

   ```

   Responses from them indicate that your subnet router is working as expected.

   For example, using private IPs in step 1:

   ```shell
   ping 10.0.0.3 -t 4
   ```

   If successful, a response from these private IP addresses displays similar to:

   ```shell
   PING 10.0.0.3 (10.0.0.3): 56 data bytes
   64 bytes from 10.0.0.3: icmp_seq=0 ttl=64 time=0.112 ms
   64 bytes from 10.0.0.3: icmp_seq=1 ttl=64 time=0.088 ms
   64 bytes from 10.0.0.3: icmp_seq=2 ttl=64 time=0.175 ms
   64 bytes from 10.0.0.3: icmp_seq=3 ttl=64 time=0.145 ms
   ```

[ar-create-a-tailscale-subnet-router]: #create-a-tailscale-subnet-router

[co-download]: /download

[docs-cli-set]: /docs/reference/tailscale-cli#set

[docs-install-aws]: /docs/install/cloud/aws

[docs-install-linux]: /docs/install/linux

[docs-install]: /docs/how-to/quickstart

[docs-subnets]: /docs/features/subnet-routers

[docs-subnets-config-windows]: /docs/features/subnet-routers?tab=windows#connect-to-tailscale-as-a-subnet-router

[docs-subnets-config-macos]: /docs/features/subnet-routers?tab=macos#connect-to-tailscale-as-a-subnet-router

[xt-aws-ec2-get-started]: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EC2_GetStarted.html

[xt-azure-vm]: https://learn.microsoft.com/en-us/azure/virtual-machines/linux/quick-create-portal?tabs=ubuntu

[xt-google-linux-vm-create]: https://cloud.google.com/compute/docs/create-linux-vm-instance
