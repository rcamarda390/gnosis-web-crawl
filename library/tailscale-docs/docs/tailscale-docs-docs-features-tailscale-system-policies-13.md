---
title: "Customize Tailscale using system policies: Change the visibility of UI items"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Change the visibility of UI items."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-12.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-14.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Change the visibility of UI items.

## Change the visibility of UI items

#### Hide the Admin Console menu item

The AdminConsole policy can be used to show or hide the Admin Console item in the Tailscale menu.

* Supported platforms: Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50

#### Hide the CLI integration installer

The CLIIntegration policy can be used to show or hide the CLI Integration item in the Tailscale settings page.

When this policy is set to hide, the following message will be displayed if the user attempts to use the app settings to install the Tailscale CLI helper in /usr/local/bin/tailscale:

* This Tailscale install is managed by your organization. Contact your administrator to get started with the Tailscale CLI.

- Supported platforms: macOS

- Possible values: show, hide

- Added in Tailscale versions: 1.68

#### Block re-authentication window

The DisableReauthWindow policy lets you suppress Tailscale's native notifications for user re-authentication. You might disable it if you do not want Tailscale to directly notify users that their key has expired. When disabled, Tailscale will attempt to send a macOS system notification when the key is expired.

* Supported platforms: macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.104

#### Hide the exit node picker

The ExitNodesPicker policy can be used to show or hide all UI items to choose an exit node in the Tailscale client.

* Supported platforms: Android, iOS, macOS, Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50, 1.66 (Android)

#### Hide network devices

The HiddenNetworkDevices policy can be used to hide one or more categories of network devices normally displayed in the Tailscale client. Administrators can choose to hide:

* devices owned by the current user
* devices owned by other users
* tagged devices

If all three options are chosen, the Network Devices menu item disappears entirely and users aren't able to discover any device in the tailnet.

## Change the visibility of UI items (cont. 1)

* Supported platforms: Android, iOS, macOS

* Possible values: String Array. Use one or more of: current-user, other-users, tagged-devices.

* Added in Tailscale versions: 1.52, 1.66 (Android)

#### Hide the Tailnet Lock settings

The ManageTailnetLock policy can be used to show or hide the Manage Tailnet Lock menu item.

* Supported platforms: Android, iOS, macOS

* Possible values: show, hide

* Added in Tailscale versions: 1.50, 1.66 (Android)

#### Hide the Network Devices menu

The NetworkDevices policy can be used to show or hide the Network Devices menu item from the Tailscale client.

* Supported platforms: Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50

#### Hide the Preferences Menu

The PreferencesMenu policy can be used to show or hide the Preferences menu item from the Tailscale client.

* Supported platforms: Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50

#### Hide the Reset To Defaults menu item

The ResetToDefaults policy can be used to show or hide the Reset to Defaults menu item in the Tailscale client.

* Supported platforms: macOS

* Possible values: show, hide

* Added in Tailscale versions: 1.50

#### Hide the Run as Exit Node menu item

The RunExitNode policy can be used to show or hide the Run as Exit Node menu item.

* Supported platforms: Android, macOS, tvOS, Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50, 1.66 (Android)

#### Hide the Start on Login menu item

The StartOnLoginMenuItem policy can be used to show or hide the Start on Login menu item.

* Supported platforms: macOS

* Possible values: show, hide

* Added in Tailscale versions: 1.50

#### Hide the debug menu

The TestMenu policy can be used to show or hide the [debug menu][docs-troubleshooting-debug] in the Tailscale client. On macOS, this system policy will also hide any information displayed when holding down the OPTION key while selecting the Tailscale menu bar item.
