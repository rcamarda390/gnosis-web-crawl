---
title: "Access TrueNAS SCALE from anywhere: Route non-tailnet traffic through TrueNAS"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/truenas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access TrueNAS SCALE from anywhere: Route non-tailnet traffic through TrueNAS."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-truenas.md
---

# Access TrueNAS SCALE from anywhere

> Source: https://tailscale.com/docs/integrations/truenas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access TrueNAS SCALE from anywhere: Route non-tailnet traffic through TrueNAS.

## Route non-tailnet traffic through TrueNAS

You can configure TrueNAS as a [subnet router][docs-subnets] for your tailnet, in cases where you can't install Tailscale on every device on your physical network.

1. Open TrueNAS SCALE.
   1. Select the Apps tab and open the Tailscale app settings.
   2. In the Route field, add a CIDR IP range to indicate which subnet will have access to the tailnet such as 192.168.0.0/24. You can add multiple routes for multiple subnets.
2. Go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and locate the TrueNAS server in the list. It should display the Subnets badge.
   1. Select the  menu, then select Edit route settings.
   2. Check the IP range boxes that correspond to the subnet routes you want to advertise, then select Save.

## Configure TrueNAS ZFS replication

Configure TrueNAS SCALE settings to allow ZFS replication for backing up files across multiple TrueNAS SCALE servers over your tailnet. This lets you replicate to remote systems without opening ports or routing traffic through bastion servers or proxies using Tailscale's direct device-to-device connections.

1. Open TrueNAS SCALE, go to the Apps tab, locate the installed Tailscale app, and select Edit.
   1. Uncheck the Userspace box and check the Host Network box.
   2. Select Save.
2. Go to the Network tab and in the Interfaces section, locate tailscale0 to confirm that rebinding occurred and there is a two-way Tailscale connection between the two TrueNAS SCALE servers.
3. Go to the System Settings tab, and select General.
   1. In the GUI section, select Settings.
   2. In the Web Interface IPv4 Address field make sure the IP address is 0.0.0.0.
   3. Select Save.
4. Go to the System Settings tab and select Services.
   1. Locate SSH, select the Edit icon, and select Advanced Settings.
   2. In the Bind Interfaces drop-down, select tailscale0.
   3. Select Save.
5. Go to the Credentials tab, then Backup Credentials.
   1. In the SSH Connections section, select Add.
   2. In the Name field, enter a name to identify the SSH connection.
   3. In the Host field, enter the 100.x.y.z tailnet address for the TrueNAS SCALE server. This IP address can be found in the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
   4. Select Save.
6. Go to the Data Protection tab. In the Replication Tasks section, select Add.
   1. In the SSH Connections drop-down box, select the SSH name added in the previous step.
   2. In the SSH Transfer Security section, make sure Encryption is selected.
   3. In the same window, select Advanced Replication Creation.
   4. In the Transport drop-down box, select SSH+NETCAT to optimize file transfer speed between two TrueNAS SCALE servers.
   5. Select Save.

## Configure TrueNAS ZFS replication (cont. 1)

Special thanks to [Tom Lawrence][xt-tom-x] at [Lawrence Systems][xt-tom-web] for the guidance on this topic.

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-device-add]: /docs/features/access-control/device-management/how-to/set-up

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-install]: /docs/how-to/quickstart

[docs-quick-exit-nodes-use]: /docs/features/exit-nodes/use

[docs-subnets]: /docs/features/subnet-routers

[xt-docker-tailscale]: https://hub.docker.com/r/tailscale/tailscale

[xt-freshports-tailscale]: https://www.freshports.org/security/tailscale

[xt-ix-systems]: https://www.ixsystems.com/

[xt-tom-web]: https://lawrencesystems.com/

[xt-tom-x]: https://x.com/tomlawrencetech

[xt-truenas-scale]: https://www.truenas.com/truenas-scale/
