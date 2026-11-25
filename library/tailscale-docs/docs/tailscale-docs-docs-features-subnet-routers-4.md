---
title: "Subnet routers: Connect to Tailscale as a subnet router (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers: Connect to Tailscale as a subnet router (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-5.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers: Connect to Tailscale as a subnet router (cont. 2).

## Connect to Tailscale as a subnet router (cont. 2)

```shell
sudo tailscale set --advertise-routes=192.0.2.0/24,198.51.100.0/24
```

Make sure to replace the subnets in the example above with the correct ones for your network. All platforms except Apple TV support both IPv4 and IPv6 subnets. Apple TV only supports IPv4 subnets.

If the device is authenticated by a user who can advertise the specified route in [autoApprovers][docs-policy-syntax-autoapprovers], the subnet router's routes will automatically be approved. You can also advertise any subset of the routes allowed by autoApprovers in the tailnet policy file. If you'd like to expose default routes (0.0.0.0/0 and ::/0), consider using [exit nodes][docs-exit-nodes] instead.

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-exit-nodes]: /docs/features/exit-nodes

#### tvOS

Apple TV devices can function as subnet routers, bringing Tailscale connectivity to networks where traditional computers might not be appropriate. The setup process is tailored to the tvOS environment and interface.

To use your Apple TV as a subnet router in your tailnet, refer to [Install Tailscale on an Apple TV][docs-appletv-advertise-subnet-router].

#### Windows

Windows systems can function effectively as subnet routers with proper configuration. Before advertising routes, you must enable IP forwarding to allow Windows to route packets between networks.

After you enable IP forwarding, run tailscale set with the --advertise-routes flag. It accepts a comma-separated list of subnet routes.

```powershell
tailscale set --advertise-routes=192.0.2.0/24,198.51.100.0/24
```

Make sure to replace the subnets in the example above with the correct ones for your network. All platforms except Apple TV support both IPv4 and IPv6 subnets. Apple TV only supports IPv4 subnets.

## Connect to Tailscale as a subnet router (cont. 3)

If the device is authenticated by a user who can advertise the specified route in [autoApprovers][docs-policy-syntax-autoapprovers], the subnet router's routes will automatically be approved. You can also advertise any subset of the routes allowed by autoApprovers in the tailnet policy file. If you'd like to expose default routes (0.0.0.0/0 and ::/0), consider using [exit nodes][docs-exit-nodes] instead.

#### Android

> Warning:
>
> Running a subnet router on a mobile phone significantly impacts battery life. This feature is primarily intended for Android TV devices or any Android device that is expected to remain connected to power.

1. Open the Tailscale app and select the avatar menu.
2. In Settings, select Subnet routing, then Add route.
3. Enter the combined IP address and subnet mask (CIDR) for your network. For example 192.168.1.0/24.
4. Select OK.
5. In the Exit Node section of the app, set the Allow LAN access toggle according to your preference.

   * Android as a subnet router but not an exit node, set the toggle to off.
   * Android as a subnet router and an exit node, set the toggle to on.

## Enable subnet routes from the admin console

The admin console provides a centralized interface for approving and managing subnet routes advertised by your devices. This step ensures that the routes you've configured on your subnet router become active in your tailnet.

> Tip:
>
> You can skip this step if you use [autoApprovers][docs-policy-syntax-autoapprovers].

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

2. Locate the Subnets badge in the devices list or use the  [property:subnet](https://console.tailscale.com/admin/machines?q=property%3Asubnet) filter to list all devices advertising subnet routes.

3. Select a device with the subnet property, then go to the Subnets section.

4. Select the routes to approve, then select Save.

You can disable [key expiry][docs-key-expiry] on your server to avoid having to periodically reauthenticate. If you use [tags][docs-tags], [key expiry is disabled by default][docs-tags-key-expiry].
