---
title: "Customize Tailscale using system policies: Configure the auto-update settings (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Configure the auto-update settings (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-7.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Configure the auto-update settings (cont. 1).

## Configure the auto-update settings (cont. 1)

To control auto-updates on all devices you can set the key InstallUpdates in your policy. Setting it to always enables auto-updates in the client, setting it to never disables them. The default value user-decides will use the value set in the admin console under Settings > Device management > Auto-update Tailscale, and let the user locally override that value in Tailscale app settings.

* Supported platforms: Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56

#### Install updates automatically (macOS)

> Note:
>
> This system policy exclusively applies to the Standalone variant of Tailscale for macOS. When you download Tailscale from the Mac App Store, the system automatically updates it for you, provided that automatic app updates are enabled.

If you are using the Standalone version of Tailscale for macOS, the client can install updates automatically. This uses the Sparkle framework. We recommend that you always turn this feature on to make sure your users receive any security updates in a timely manner. To do so, use the boolean policy with key SUAutomaticallyUpdate. Note, when the policy is set to true users may need to confirm the update before it is applied.

However, if you manually manage updates, or prefer your users to be notified to manually update, you can disable the automatic installation. When SUAutomaticallyUpdate is set to false, the Standalone variant of Tailscale for macOS will require user input before updates are installed.

* Supported platforms: macOS (standalone variant only)

* Possible values: Boolean

* Added in Tailscale versions: 1.52

#### Check for updates automatically (macOS)

> Note:
>
> This system policy exclusively applies to the Standalone variant of Tailscale for macOS. When you download Tailscale from the Mac App Store, the system automatically updates it for you, provided that automatic app updates are enabled.

## Configure the auto-update settings (cont. 2)

If you are using the Standalone version of Tailscale for macOS, the client will periodically check for updates automatically and notify the user that a new version is available. This uses the Sparkle framework. We recommend that you leave this feature on to make sure your users receive any security updates in a timely manner.

However, you might prefer to manually deploy updates and disable notifications of new available versions. To do so, use the boolean policy with key SUEnableAutomaticChecks. When it is set to true, the Standalone variant of Tailscale for macOS will automatically check for updates. Set this value to false to disable automatically checking for updates.

* Supported platforms: macOS (standalone variant only)

* Possible values: Boolean

* Added in Tailscale versions: 1.46

#### Manage unstable versions availability

Starting in Tailscale v1.60, the Standalone variant of Tailscale for macOS lets a user opt into receiving unstable releases of the client, with a toggle presented in the Settings user interface:

The macOS client Settings dialog with the About pane opened. Highlighting the 'Update to unstable versions' toggle.

You can set a value for the UnstableUpdates policy to force a specific value for this setting. For example, setting UnstableUpdates to never means that your users won't be able to update to unstable versions of the client. You can deploy this policy to prevent non-tech-savvy users from enrolling in pre-release builds of the client, which might be more prone to issues.

* Supported platforms: macOS (standalone variant only)

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.60
