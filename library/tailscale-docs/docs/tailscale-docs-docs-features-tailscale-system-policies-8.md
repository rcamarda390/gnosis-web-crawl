---
title: "Customize Tailscale using system policies: Configure the exit node settings (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Configure the exit node settings (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-9.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Configure the exit node settings (cont. 2).

## Configure the exit node settings (cont. 2)

#### Set a different exit node when forced

The ExitNode.AllowOverride system policy lets users select a different exit node when the ExitNodeID=auto:any system policy is enabled, requiring the use of an exit node.

* Supported platforms: Linux, macOS, Windows

* Possible values: Boolean

* Added in Tailscale versions: 1.88, 1.102 (Linux)

## Show contact information for your organization

#### Set an info message

Use the ManagedByCaption policy to specify a caption to be displayed in the Managed By section in the Tailscale client. Use this string value to provide your users with information on how to reach support resources for Tailscale in your organization.

* Supported platforms: Android, iOS, macOS, Windows

* Possible values: any String

* Added in Tailscale versions: 1.52, 1.62 (Windows), 1.66 (Android)

#### Set your organization name

Use the ManagedByOrganizationName policy to specify the name of the organization managing Tailscale, for instance *"XYZ Corp, Inc."*.

The value will be displayed in the Tailscale client, so that users can reach your internal support resources.

* Supported platforms: Android, iOS, macOS, Windows

* Possible values: any String

* Added in Tailscale versions: 1.52, 1.62 (Windows), 1.66 (Android)

#### Set a support URL

Use the ManagedByURL policy to specify a URL pointing to a help desk webpage, or other helpful resources for users in the organization. Selecting the Support button in the Tailscale UI will open this webpage.

* Supported platforms: Android, iOS, macOS, Windows

* Possible values: a valid URL

* Added in Tailscale versions: 1.52, 1.62 (Windows), 1.66 (Android)

## Other settings

#### Set whether to allow incoming connections

The AllowIncomingConnections policy decides whether Tailscale should allow incoming connections to the device (also known as "shields up"). This blocks any incoming connections over Tailscale by overriding the [access control policies][docs-access-control] to deny access to the device.

* Supported platforms: Android, iOS, Linux, macOS, tvOS, Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56, 1.66 (Android), 1.102 (Linux)

#### Set Tailscale to always be connected

The AlwaysOn.Enabled system policy prevents users from disconnecting from the tailnet or exiting the client. When you enable this policy, you can also enable the [AlwaysOn.OverrideWithReason][ar-disconnect-reason] policy to require a reason for disconnecting, and then use the [ReconnectAfter][ar-reconnect-timer] system policy to set a timer that defines how long the client can stay disconnected from the tailnet.

> Warning:
>
> Tailscale deprecated the ForceEnabled system policy in version 1.84. It will continue to work, however, we recommend using the [AlwaysOn.Enabled][ar-always-connected] system policy instead.

* Supported platforms: iOS, macOS, Windows

* Possible values: Boolean

* Added in Tailscale versions: 1.84

#### Set a required reason for disconnection

The AlwaysOn.OverrideWithReason system policy requires users to submit a reason when disconnecting the Tailscale client. This system policy is only available if [AlwaysOn.Enabled][ar-always-connected] is also enabled. User-provided reasons display in the [Configuration logs](https://console.tailscale.com/admin/logs) page of the admin console.

On Windows and macOS, a user can provide a reason in one of the following ways:
