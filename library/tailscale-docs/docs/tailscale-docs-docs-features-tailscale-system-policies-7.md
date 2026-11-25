---
title: "Customize Tailscale using system policies: Configure the exit node settings"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Configure the exit node settings."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-8.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Configure the exit node settings.

## Configure the exit node settings

#### Advertise exit node

The AdvertiseExitNode policy controls whether the device advertises itself as an exit node for use by other users and their devices.

* Supported platforms: Android, Linux, macOS, tvOS, Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56, 1.102 (Linux)

#### Suggest allowed forced exit nodes

The AllowedSuggestedExitNodes policy controls which exit nodes Tailscale recommends in its clients and through the [tailscale exit-node suggest][docs-cli-exit-node] command. It also limits automatic selection when [ExitNodeID][ar-exit-node-force-use] is auto:any. Set this policy to a list of exit node IDs. Find each ID on the [Machines](https://console.tailscale.com/admin/machines) page of the admin console or through the [Tailscale API][docs-api].

If AllowedSuggestedExitNodes is unset, then all exit nodes are allowed. If AllowedSuggestedExitNodes is set but empty (contains no exit node IDs), then no exit nodes are allowed.

Other exit nodes not specified by this policy are allowed to be used, but they won't be recommended.

* Supported platforms: iOS, Linux, macOS, Windows

* Possible values: Not set, an empty set, or a list of strings of exit node device IDs

* Added in Tailscale versions: 1.70, 1.102 (Linux)

#### Toggle Local Network Access when an exit node is in use

The Allow Local Network Access menu item lets your users control whether they can still access devices on the local network while using an exit node. If you prefer to control this setting on behalf of your users, the ExitNodeAllowLANAccess policy can be used to do so. For more information about this feature, refer to the [Exit Nodes topic][docs-exit-nodes-use-exit-node].

For more information, refer to [Local network access][docs-exit-node-local-network-access].

* Supported platforms: Android, iOS, Linux, macOS, Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56, 1.66 (Android), 1.102 (Linux)

## Configure the exit node settings (cont. 1)

#### Force an exit node to always be used

The ExitNodeID policy forces the Tailscale client to always use the given exit node. This can be useful if you prefer to route all internet traffic through a node for inspection or logging purposes. Users won't be able to disable or choose another exit node when this policy is active. A message will be displayed in the client UI informing users about this restriction.

The value for this key should be the ID of an exit node device, or auto:any.

If you specify the ID of an exit node device, that device will serve as the mandated exit node for your tailnet. You can find the ID for any device in your tailnet by looking at the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, or by using the [Tailscale API][docs-api].

Set ExitNodeID to auto:any to require an exit node that Tailscale selects automatically. To limit the choices, set [AllowedSuggestedExitNodes][ar-exit-node-allowed] to a list of permitted exit nodes.

If you use this policy but want to let users select a different exit node, you can include the ExitNode.AllowOverride system policy as well.

Note that if a forced exit node goes offline, internet connectivity will be unavailable on client devices until the exit node comes back online. The same is true if you specify auto:any and all of your exit nodes go offline.

Also note that if a client device is unable to reach a specified exit node, internet connectivity will be unavailable. This scenario can occur when there is a captive portal (such as when needing to authenticate to Tailscale), or when the client is unable to reach the Tailscale coordination server.

* Supported platforms: Android, iOS, Linux, macOS, Windows

* Possible values: String, either an exit node ID or auto:any

* Added in Tailscale versions: 1.56, 1.66 (Android), 1.70.0 for auto:any, 1.102 (Linux)

The macOS client menu with 'Using Exit Node'. The exit node menu has disabled options.
