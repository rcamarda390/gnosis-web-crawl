---
title: "SSH into a Linux VM"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/connect-ssh-linux-vm.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use SSH into a Linux VM."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-connect-ssh-linux-vm-2.md
---

# SSH into a Linux VM

> Source: https://tailscale.com/docs/how-to/connect-ssh-linux-vm.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSH into a Linux VM.

Last validated Dec 8, 2025

This topic provides details about making an SSH session to a Linux VM on your Tailscale network (known as a tailnet).

## Prerequisites

* You need a [Tailscale account][docs-install]
* You need a Linux VM. The following topics provide details for setting up a Linux VM using common cloud providers:
  * [Create a Linux VM on Azure][xt-entra-vm]
  * [Create a Linux VM on AWS][xt-aws-ec2-get-started]
  * [Create a Linux VM on GCP][xt-google-linux-vm-create]
* You need [Tailscale installed on your Linux VM][docs-install-linux]
* You need [Tailscale installed on your local machine][co-download]

## Configure Tailscale SSH

1. Start by accessing your VM to install Tailscale.

   > Note:
   >
   > This will most likely be the cloud-provided SSH mechanism and may require you to temporarily open up port 22 on that VM to your corporate network or the internet.

2. In a terminal window on the VM, run the [tailscale set][docs-tailscale-up] command to advertise SSH for that VM:

   ```shell
   tailscale set --ssh
   ```

3. Open the [Access controls](https://console.tailscale.com/admin/acls) page of the Tailscale admin console and add the following lines to your tailnet policy file to allow network connectivity to the VM:

   ```json
   "grants": [
     {
       "src": ["<your tailscale username>"],
       "dst": ["<your vm's tailscale ip address>"],
       "ip": ["22"]
     }
   ]
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

   You can find your VM's Tailscale IP address on the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, and you can find your Tailscale username on the [Users](https://console.tailscale.com/admin/users) page. You don't need to replace existing access control policies if you have any, just add this new rule. Here's an example:

   ```json
   "grants": [
     {
       "src": ["john.doe@domain.com"],
       "dst": ["100.64.65.66"],
       "ip": ["22"]
     }
   ]
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

4. In the same tab, add the following rules to the SSH section of your tailnet policy file to allow SSH access to the VM:

   ```json
   "ssh": [
     { "action": "accept",
       "src": ["your tailscale username"],
       "dst": ["autogroup:self"],
       "users": ["root","autogroup:nonroot", "<your-local-username>"]
     }
   ],
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

## Configure Tailscale SSH (cont. 1)

5. If you have a local username (such as local-user) defined on the VM, you should add it to the users array in the ssh section. You don't need to replace existing SSH policies if you have any, just add this new rule. Here's an example:

   ```json
   "ssh": [
     { "action": "accept",
       "src": ["john.doe@example.com"],
       "dst": ["autogroup:self"],
       "users": ["root","autogroup:nonroot", "local-user"]
     }
   ],
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]
