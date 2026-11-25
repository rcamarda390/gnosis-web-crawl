---
title: "Customize Tailscale using system policies: Other settings (cont. 7)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Other settings (cont. 7)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-11.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-13.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Other settings (cont. 7).

## Other settings (cont. 7)

* Supported platforms: macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.96

#### Automatically start Tailscale when the user logs in

The first time the application is opened on a Mac, Tailscale installs a macOS login helper. This lets Tailscale start automatically when the user logs into their account. The TailscaleStartOnLogin boolean policy controls whether the login helper should start Tailscale at login time.

* Supported platforms: macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.46

#### Set unattended mode

The UnattendedMode policy sets the Unattended Mode option.

* Supported platforms: Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.52

#### Set whether the device uses Tailscale DNS settings

The UseTailscaleDNSSettings policy instructs Tailscale whether to apply its DNS configuration when the tunnel is connected. This policy is the equivalent to [tailscale set --accept-dns][docs-cli-set] and lets administrators override the DNS preference chosen by the user when necessary.

* Supported platforms: Android, iOS, Linux, macOS, tvOS, Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56, 1.66 (Android), 1.102 (Linux)

#### Set whether the device accepts Tailscale subnets

The UseTailscaleSubnets policy instructs Tailscale whether to accept subnets advertised by other nodes in your tailnet. This is the equivalent of [tailscale set --accept-routes][docs-cli-set]. If this is off, the device won't reach other devices behind a subnet router. When no value is specified for this policy, Tailscale defaults to true on Windows, macOS, Android, and iOS and false on Linux/BSD.

* Supported platforms: Android, iOS, Linux, macOS, tvOS, Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.56, 1.66 (Android), 1.102 (Linux)

#### Set whether device hostnames can be modified

## Other settings (cont. 8)

The Hostname policy lets IT administrators override the hostname configured in the operating system and reported to the coordination server. This can be particularly useful on mobile devices, where the hostname provided by the operating system usually only contains the device's manufacturer name and model.

* Supported platforms: Android, iOS, Linux, macOS, tvOS, Windows

* Possible values: A String value such as user-macbook-pro

* Added in Tailscale versions: 1.80, 1.102 (Linux)

#### Encrypt node state file

The EncryptState policy instructs Tailscale to only store the node state file in encrypted format on disk. The node state file contains credentials, like the [node and machine keys][bl-key-management], that could be copied to a different device if stored unencrypted.

> Note:
>
> Android, iOS, macOS (App Store variant), and tvOS always store the state file encrypted regardless of this policy. This policy only affects the behavior on Windows and macOS (Standalone variant).

* Supported platforms: Linux, macOS (standalone variant only), Windows

* Possible values: Boolean

* Added in Tailscale versions: 1.86, 1.102 (Linux)
