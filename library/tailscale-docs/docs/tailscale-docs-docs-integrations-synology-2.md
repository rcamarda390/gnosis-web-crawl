---
title: "Access Synology NAS from anywhere: Enable outbound connections"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/synology.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access Synology NAS from anywhere: Enable outbound connections."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-synology.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-synology-3.md
---

# Access Synology NAS from anywhere

> Source: https://tailscale.com/docs/integrations/synology.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Synology NAS from anywhere: Enable outbound connections.

## Enable outbound connections

> Note:
>
> Synology DSM7 introduced tighter restrictions on what packages are allowed to do. If you're running DSM6, Tailscale runs as root with full permissions and these steps are not required.

By default, Tailscale on Synology with DSM7 only lets you make inbound connections to your Synology device but outbound Tailscale access from other apps running on your Synology is not enabled.

The reason for this is that the Tailscale package does not have permission to create a [TUN device][xt-wikipedia-tuntap].

To enable TUN, to permit outbound connections from other things running on your Synology device:

1. Make sure you're running Tailscale v1.22.2 or later

2. In Synology, go to Control Panel > Task Scheduler, select Create, and select Triggered Task.

3. Select User-defined script.

4. When the Create task window appears, select General.

5. In General Settings, enter a task name, select root as the user that the task will run for, and select Boot-up as the event that triggers the task. Ensure the task is enabled.

6. Select Task Settings and enter the following for User-defined script.

   ```shell
   /var/packages/Tailscale/target/bin/tailscale configure-host; synosystemctl restart pkgctl-Tailscale.service
   ```

   If you're curious what it does, you can read the [configure-host code][xt-gh-tailscale-cli-synology].

7. Select OK to save the settings.

8. Reboot your Synology device. Alternatively, to avoid a reboot, run the user-defined script as root on the device to restart Tailscale.

Your TUN settings should now be persisted across reboots of your device.

> Note:
>
> Upgrading the Tailscale package will require the script to run again. When you upgrade Tailscale, run the script as root, or reboot your Synology device.

## Adjust Synology firewall settings

By enabling TUN, Tailscale traffic will be subject to Synology's built-in firewall.

The firewall is disabled by default. However, if you have it enabled, add an exception for the Tailscale subnet, 100.64.0.0/10. In Main menu > Control Panel > Security > Firewall, add a firewall rule in the default profile that lets traffic through from the source IP subnet 100.64.0.0 with subnet mask 255.192.0.0.

## Troubleshooting

If your Synology NAS cannot connect to your tailnet after uninstalling and re-installing the Tailscale app, we recommend the following steps:

1. SSH into your NAS and run the command:

   ```shell
   sudo tailscale up
   ```

2. Enter the password for your NAS (if prompted), then copy the provided URL.

   ```shell
   To authenticate, visit:
   https://login.tailscale.com/a/xxxxxxxxxx
   Success.
   ```

3. Paste the URL into your web browser, authenticate to your tailnet, then open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console to verify that your NAS is connected to the tailnet.
