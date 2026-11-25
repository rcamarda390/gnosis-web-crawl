---
title: "Customize Tailscale using system policies: Other settings (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Other settings (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-10.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Other settings (cont. 1).

## Other settings (cont. 1)

* Enter the reason in a dialog that appears in the client UI when attempting to disconnect from the tailnet or exit the client.
* Use the CLI command [tailscale down --reason "<description>"][docs-cli-down], providing the description in quotes. For example, tailscale down --reason "DNS issues".

On iOS, a user can provide a reason from the dialog box that displays in the client UI. The CLI command method is not supported.

* Supported platforms: iOS, macOS, Windows

* Possible values: Boolean

* Added in Tailscale versions: 1.84

#### Set an auth key

The AuthKey system policy lets you specify an [auth key][docs-auth-keys] to authenticate managed devices without user interaction. All clients automatically try to use the auth key when launched unless the client is already logged in to Tailscale.

> Danger:
>
> Storing authentication keys within an MDM solution poses a significant security risk. If the MDM becomes compromised, the attacker could access the auth keys and use them to authenticate with their target's network. Only consider this option after carefully reviewing the organization's security posture. For example, make sure you configure the auth keys specifically for the [tags][docs-tags] of the device and that [access control policies][docs-access-control] only grant necessary access between the tailnet and the tagged device.
>
> If you suspect an auth key has been compromised, [revoke the auth key][docs-auth-keys-revoke].

* Supported platforms: Android, iOS, Linux, macOS, tvOS, Windows

* Possible values: A Tailscale auth key. We recommend you use a one-off auth key.

* Added in Tailscale versions: 1.74, 1.102 (Linux)

#### Specify the device serial number

## Other settings (cont. 2)

On iOS and tvOS, third-party apps like Tailscale cannot access the device serial number unless an MDM solution is configured to provide Tailscale with it. The DeviceSerialNumber policy can be set to a string value to provide Tailscale with the serial number of the device. When [posture checking is enabled][ar-posture-checking] on these two platforms and DeviceSerialNumber is non-empty, the serial number will be reported to the coordination server and will appear in the admin console.

* Supported platforms: iOS, tvOS

* Possible values: a String containing the device serial number

* Added in Tailscale versions: 1.70

#### Set excluded applications

The ExcludedPackageNames system policy lets you specify a comma-separated list of Android package names that will be excluded from routing and DNS using Tailscale, even when Tailscale is connected. For more information, refer to the [app-based split tunneling][docs-android-app-split-tunneling] topic.

This policy is only supported on Android.

* Supported platforms: Android

* Possible values: String (a comma-separated list of application package names, such as com.google.android.apps.maps,com.google.android.calendar)

* Added in Tailscale versions: 1.70

#### Force Tailscale IP registration in Active Directory

The EnableDNSRegistration system policy enforces DNS registration and dynamic DNS updates for the Tailscale interface in Active Directory. This policy also prevents Tailscale from modifying the settings configured in the network adapter's properties or by other means.

This policy is only supported on Windows.

* Supported platforms: Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.84

#### Force Tailscale to always be running

> Warning:
>
> Tailscale deprecated the ForceEnabled system policy in version 1.84. It will continue to work, however, we recommend using the [AlwaysOn.Enabled][ar-always-connected] system policy instead.
