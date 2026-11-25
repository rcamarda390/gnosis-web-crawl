---
title: "Customize Tailscale using system policies: Reload the system policy on a device"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Reload the system policy on a device."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-6.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Reload the system policy on a device.

## Reload the system policy on a device

The Tailscale client automatically applies changes in the policy settings from MDM and Group Policy as soon as the OS notifies the client of the changes. If you configure policy settings using other mechanisms, such as by manually creating Registry values on Windows, you can use the Tailscale CLI command [tailscale syspolicy reload][docs-cli-syspolicy] to forcibly reload and reapply the changed policy settings. The output will also display system policy errors that exist.

```shell
Name                      Origin             Value        Error
----                      ------             -----        -----
AdminConsole              Platform (Device)               {unexpected key value type}
AllowIncomingConnections  Platform (Device)  never
Tailnet                   Platform (Device)  example.com
TestMenu                  Platform (Device)  show
```

> Note:
>
> Using the Tailscale CLI command [tailscale syspolicy reload][docs-cli-syspolicy] does not trigger Group Policy or MDM synchronization. The timing of pushing configured policy settings to managed devices depends on the OS and the MDM solution.

## Available system policies

The following is a list of the system policies observed by the Tailscale clients.

## Configure the auto-update settings

#### Hide the auto-update settings (macOS)

> Note:
>
> This system policy exclusively applies to the Standalone variant of Tailscale for macOS. When you download Tailscale from the Mac App Store, this setting is always hidden in Tailscale. Update settings should instead be managed in the Mac App Store.

If you do not want to allow the user to turn the automatic installation of updates on or off, you can use the ApplyUpdates policy. When this setting is set to hide, the Automatically install updates menu item won't be shown to the user, and the user won't be able to configure automatic updates.

* Supported platforms: macOS (standalone variant only)

* Possible values: show, hide

* Added in Tailscale versions: 1.52

#### Check for updates automatically (Windows)

The Tailscale client for Windows will periodically check for updates and notify the user that a new version is available. We recommend that you leave this feature on to make sure your users receive any security updates in a timely manner.

However, you might prefer to manually deploy updates and disable notifications of new available versions, or enable auto-updates on all devices. To do so, use the policy with key CheckUpdates. The default user-decides value will enable update checks, but allow the user to manually disable them. Set this value to never to disable automatically checking for updates. Set this value to always to disallow users to opt-out of update checks.

* Supported platforms: Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56

#### Install updates automatically (Windows)

The Tailscale client for Windows can also install updates automatically. We recommend that you always turn this feature on to make sure your users receive any security updates in a timely manner.
