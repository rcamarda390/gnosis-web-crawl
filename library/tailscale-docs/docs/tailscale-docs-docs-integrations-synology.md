---
title: "Access Synology NAS from anywhere"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/synology.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access Synology NAS from anywhere."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-synology-2.md
---

# Access Synology NAS from anywhere

> Source: https://tailscale.com/docs/integrations/synology.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Synology NAS from anywhere.

Last validated Jan 5, 2026

Tailscale lets you remotely access your Synology NAS.

## Features and benefits

When a Synology NAS device is connected, Tailscale supports the following:

* Log in using a [supported identity provider][docs-sso-providers].
* Access your Synology device from anywhere, [without opening firewall ports][bl-how-nat-traversal-works].
* Share your Synology device with designated Tailscale users, using [node sharing][docs-sharing].
* Restrict and control access to your Synology device using [access control policies][docs-access-control].
* Use your Synology device as a [subnet router][docs-subnets] to provide external access to your LAN.
* Designate your Synology device as an [exit node][docs-exit-nodes] for secure internet access for your other tailnet devices from anywhere.

## Install Tailscale

Install Tailscale by downloading the DSM package from the Tailscale package server and installing it on your Synology device.

> Note:
>
> The Tailscale package published in the Synology Package Center is no longer supported and does not reflect the most recently released version of Tailscale. Install the package manually using the following steps.

1. [Download][pk-stable-synology] the DSM package from the Tailscale package server site.

   > Note:
   >
   > To determine which download is appropriate for your Synology device, visit the [Synology and SynoCommunity Package Architectures][xt-gh-synology-packages] page and look up your architecture by Synology model. Then, find the SPK download at [Tailscale Packages][pk-home] that corresponds to your model. Synology packages (SPKs) are available from both [stable][pk-stable-synology] and [unstable][pk-unstable-synology] release tracks.

2. [Manually install][xt-synology-docs-install] the DSM package onto your Synology device.

3. After the Tailscale app is installed, follow the instructions to log in to your Tailscale network (known as a tailnet) using your preferred identity provider. If you don't already have a Tailscale account, a free account will be created automatically.

The Synology login prompt.

4. After you authenticate to the tailnet, you can connect to your Synology device from your PC, laptop, phone, or tablet by [installing Tailscale on another device][co-download].

5. The Tailscale daemon [tailscaled][docs-tailscaled] should now be running on your Synology device. You can configure it either by using the Tailscale package's Synology web UI or by using the [Tailscale CLI][docs-cli] over SSH.

> Note:
>
> For instructions on using SSH to access Synology, refer to the topic [How can I sign in to DSM/SRM with root privilege via SSH?][xt-synology-docs-ssh] in Synology's documentation.

To keep Tailscale current after you install it, [schedule automatic updates][ar-schedule-auto-updates].

## Schedule automatic updates

Create a scheduled task to automatically fetch and install Tailscale client updates.

1. In DSM, go to Control Panel > Task Scheduler, then select Create > Scheduled Task.

2. Select User-defined script.

3. In the General Settings tab, enter a task name and select the User: as root.

4. Go to the Schedule tab, select Run on the following days, then Run on the follow days, and choose an increment such as Daily.

5. Go to the Task Settings tab and enter the following for User-defined script:

   ```shell
   tailscale update --yes
   ```

6. Select OK to save the settings.
