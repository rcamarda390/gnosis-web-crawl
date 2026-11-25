---
title: "Access Unraid NAS from anywhere: Unraid as a Tailscale exit node"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/unraid.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access Unraid NAS from anywhere: Unraid as a Tailscale exit node."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-unraid.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-unraid-3.md
---

# Access Unraid NAS from anywhere

> Source: https://tailscale.com/docs/integrations/unraid.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Unraid NAS from anywhere: Unraid as a Tailscale exit node.

## Unraid as a Tailscale exit node

You can configure the Unraid server as an [exit node][docs-exit-nodes] to route traffic for other devices in the tailnet using the Unraid server. This can be useful when using an untrusted Wi-Fi connection in a coffee shop or accessing online services (such as banking) that require devices to be in a specific country or region.

1. To configure Unraid as an exit node open the Unraid web interface.
   1. Select Plugins.
   2. Select Tailscale by selecting the Tailscale logo.
   3. Ensure you are authenticated properly to your tailnet by selecting the user avatar / logo in the top right.
      1. Once logged in, you will be able to select which exit node Unraid should use or enable Unraid to be an exit node.
   4. To configure Unraid to be an exit node for your tailnet.
      1. Select Run as Exit Node from the Exit node UI.
   5. To configure Unraid to use an exit node elsewhere in your tailnet.
      1. Select node name from the Exit node UI.

After you configure the Unraid side, you must approve the exit node request in the Tailscale admin console.

> Tip:
>
> You can [configure autoApprovers][docs-auto-approvers] to automatically approve new exit node requests.

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
   1. Locate the Unraid server in the list. If configured correctly it will display the Exit Node badge.
   2. Each exit node requires manual approval. To approve devices as an exit node, in the Tailscale admin console, select the  menu next to the exit node, then select Edit route settings.
   3. Check the Use as exit node box, then select Save.

To configure other devices in your tailnet to use the Unraid server as an exit node, refer to [Use exit nodes][docs-quick-exit-nodes].

## Unraid as a Tailscale subnet router

You can configure the Unraid server as a [subnet router][docs-subnets] to access any devices or exit nodes in your physical network that cannot be added to your tailnet. For example, you can remotely connect to a printer.

1. Open the Unraid web interface.
   1. Select the terminal icon (>\_) in the main menu.
   2. Enter the following commands:

      ```shell
      tailscale up --advertise-routes=192.0.2.0/24
      ```

      If you want to add multiple subnets, you can include additional CIDR IP ranges separated by a comma.

      ```shell
      tailscale up --advertise-routes=192.168.1.0/24,198.160.50.0/24
      ```

2. Go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and locate the Unraid server in the list. It should display the Subnets badge.
   1. Select the  menu, then select Edit subnet routes.
   2. Check the IP range boxes that correspond to the subnet routes you want to advertise, then select Save.

3. Go back to the Unraid web interface, open the Tailscale app, and verify that subnets are enabled.

## Native Docker and Tailscale integration

As of Unraid v7, you can automatically join containers created on an Unraid server to your tailnet. This lets each container appear as a unique device in your tailnet. A case for this would be sharing a service with a non-tailnet user or device, without sharing the Unraid server through Tailscale.

Refer to the [Unraid maintained documentation][xt-unraid-tailscale-docker] for more information about integration.
