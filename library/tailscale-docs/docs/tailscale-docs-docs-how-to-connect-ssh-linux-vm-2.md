---
title: "SSH into a Linux VM: Use Tailscale SSH"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/connect-ssh-linux-vm.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use SSH into a Linux VM: Use Tailscale SSH."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-connect-ssh-linux-vm.md
---

# SSH into a Linux VM

> Source: https://tailscale.com/docs/how-to/connect-ssh-linux-vm.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSH into a Linux VM: Use Tailscale SSH.

## Use Tailscale SSH

1. In a terminal window on your local machine, SSH to your VM:

   ```shell
   ssh <your-vm-ip-address>
   ```

2. If you need to use your local account just reference it before the IP address (user@IP) when running the SSH command. You can also use the [MagicDNS][docs-magicdns] hostname of the machine. For example:

   ```shell
   ssh local-user@100.64.65.66
   ```

3. If you haven't already, you can close the SSH port on your cloud VM and re-run the Tailscale SSH command to verify it is working.

> Note:
>
> We strongly recommend that you do not keep the SSH port exposed for prolonged periods of time especially to the internet. If you need to open this port for this test, after you are done testing, make sure you close the port or delete your test VM.

[co-download]: /download

[docs-install-linux]: /docs/install/linux

[docs-install]: /docs/how-to/quickstart

[docs-magicdns]: /docs/features/magicdns

[docs-tailscale-up]: /docs/reference/tailscale-cli/up

[xt-aws-ec2-get-started]: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EC2_GetStarted.html

[xt-entra-vm]: https://learn.microsoft.com/en-us/azure/virtual-machines/linux/quick-create-portal?tabs=ubuntu

[xt-google-linux-vm-create]: https://cloud.google.com/compute/docs/create-linux-vm-instance
