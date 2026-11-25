---
title: "Customize Tailscale using system policies: Other settings (cont. 5)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Other settings (cont. 5)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-10.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-12.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Other settings (cont. 5).

## Other settings (cont. 5)

The LoginURL policy can be used to specify a custom coordination server URL. This should not be changed unless you are not using the standard Tailscale server. Use this policy if you're deploying your own server, such as Headscale.

\- The now-deprecated key ControlURL was used in early versions of Tailscale for macOS and iOS

#### Set a machine certificate subject

The MachineCertificateSubject policy enables signed registration requests with an externally-provisioned machine certificate. This policy is only applicable to particular enterprise customers and they receive further documentation on how to correctly configure this option.

* Supported platforms: Windows

* Possible values: consult customer-specific documentation

* Added in Tailscale versions: 1.52

#### Enable gathering device posture data

The PostureChecking policy enables gathering of [device posture][docs-device-posture] data.

* Supported platforms: iOS, Linux, macOS, tvOS, Windows

* Possible values: always, never, user-decides

* Added in Tailscale versions: 1.52, 1.102 (Linux)

#### Set a reconnection timer

The ReconnectAfter system policy lets your organization set a timer that indicates how long the client can remain disconnected from the tailnet. You can use this with or without the [AlwaysOn.Enabled][ar-always-connected] policy.

* Supported platforms: Android, Linux, macOS, Windows

* Possible values: Refer to https\://pkg.go.dev/time#ParseDuration for information about the supported duration strings.

* Added in Tailscale versions: 1.84, 1.86 (macOS), 1.102 (Linux)

#### Set a suggested or required tailnet

## Other settings (cont. 6)

The Tailnet policy lets the organization specify one or more tailnets to suggest or require during device registration. Set the policy value to a comma-separated list of [tailnet IDs][docs-tailnet-name-tailnet-id] or organization IDs such as T123456CNTRL,o123456CNTRL or required:T123456CNTRL,o123456CNTRL. A tailnet ID will suggest or restrict logging in to a specific tailnet. An organization ID will suggest or restrict logging to any tailnet in that organization.

Users will be guided to the correct IdP and tailnet based on the policy. If the policy value is prefixed with required:, Tailscale requires one of those values and won't allow devices to be registered in any other tailnet.

* Supported platforms: Android, iOS, Linux, macOS, tvOS, Windows

* Possible values: String (a comma-separated list of tailnet IDs or organization IDs)

* Added in Tailscale versions: 1.52, 1.66 (Android), 1.102 (Linux)

#### Suppress the first launch onboarding flow

The OnboardingFlow policy lets you disable the client onboarding flow that appears when you start Tailscale on a device for the first time. You might disable it if end-users are already familiar with the product and can get started on their own. On macOS, you would typically set up the VPN configuration automatically using a configuration profile when disabling the onboarding flow.

> Warning:
>
> Tailscale deprecated the TailscaleOnboardingSeen system policy in version 1.86. It will continue to work, but we recommend using the OnboardingFlow system policy instead.

* Supported platforms: Android, macOS, Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.86

#### Suppress the app window intro flow

The AppIntroShown policy lets you disable the "Welcome to the Tailscale app" modal window introduction that appears when you log in to Tailscale on a device for the first time. You might disable it if end-users are already familiar with the product and can get started on their own.
