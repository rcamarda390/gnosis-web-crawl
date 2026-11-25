---
title: "Customize Tailscale using system policies: Other settings (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Other settings (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-11.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Other settings (cont. 3).

## Other settings (cont. 3)

When set to true, the ForceEnabled boolean policy instructs Tailscale to always be connected and actively monitor the tunnel state for disconnections. The Disconnect toggle will be disabled, to prevent users from disabling the VPN themselves. An attempt to disconnect will present a banner informing the user the organization's policy prevents Tailscale from being disconnected. If the client detects the VPN tunnel is down because the Tailscale VPN process was terminated, Tailscale will automatically restart it and reconnect.

This policy should always be used together with an always-on VPN configuration profile (available on supervised iOS devices). You might also want to set VPNOnDemandSettings to hide, to prevent the user from interacting with your on-demand VPN configuration.

* Supported platforms: Android, iOS, macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.52

#### Suppress DHCP Option 121 warnings

DHCP Option 121 lets a DHCP server on a LAN advertise routing rules for a given CIDR range without user input. While this feature is used on a very small number of networks to deploy routing rules to clients, it can also be misused by an attacker in a privileged position on the LAN to mislead clients into routing traffic meant for the Tailscale interface outside of the Tailscale tunnel. This malicious use of DHCP 121 is also known as the [TunnelVision][bl-tunnelvision] vulnerability (CVE-2024-3661).

By default, Tailscale v1.68 and later detect when DHCP Option 121 is being used, and the client will display a warning to the user in the UI when usage of this option is detected. You may set the HideDHCP121Warnings system policy to true to hide such warnings if you have a legitimate need to use Option 121.

* Supported platforms: macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.68

#### Set included applications

## Other settings (cont. 4)

The IncludedPackageNames system policy lets you specify a comma-separated list of Android package names that will be forced to use Tailscale for routing and DNS whenever Tailscale is connected. Other apps will ignore Tailscale whenever a value is defined for this policy. For more information, refer to the [app-based split tunneling][docs-android-app-split-tunneling] topic.

This policy is only supported on Android.

* Supported platforms: Android

* Possible values: String (a comma-separated list of application package names, such as com.google.android.apps.maps,com.google.android.calendar)

* Added in Tailscale versions: 1.70

#### Suppress IP Address Copied notifications

When you use the Tailscale menu bar item to copy to the Clipboard the IP address of a device, a notification displaying the IP address is presented. The IPAddressCopiedAlertSuppressed policy can be used to suppress this Copied IP address to clipboard notification.

* Supported platforms: macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.50

#### Set the key expiration notice period

The KeyExpirationNotice policy controls how long before key expiry should a notice be displayed. The default is 24 hours.

* Supported platforms: iOS, macOS, Windows

* Possible values: Go-style Duration, for example, 24h or 5h25m30s

* Added in Tailscale versions: 1.50 (Windows), 1.58 (macOS, iOS)

#### Set a custom browser for authentication

The AuthBrowser.macos policy controls the browser used to open authentication URLs. The value should be set to the bundle identifier of the preferred browser. If the specified bundle is not present, the user's default system browser will be used.

* Supported platforms: macOS

* Possible values: A String value such as com.apple.Safari

* Added in Tailscale versions: 1.94

#### Set a custom coordination server URL
