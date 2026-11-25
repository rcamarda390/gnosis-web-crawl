---
title: "Customize Tailscale using system policies: Available settings (cont. 5)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Available settings (cont. 5)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-5.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Available settings (cont. 5).

## Available settings (cont. 5)

| Category              | Policy key                                                                           | Supported platforms                             |
| --------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------- |
| UI visibility         | RunExitNode                                | Android, macOS, tvOS, Windows                   |
| UI visibility         | StartOnLoginMenuItem                         | macOS                                           |
| UI visibility         | TestMenu                                                   | macOS, Windows                                  |
| UI visibility         | UpdateMenu                                                | iOS, macOS (standalone variant only), Windows   |
| UI visibility         | VPNOnDemandSettings                           | iOS, macOS                                      |

## How to apply system policies

> Note:
>
> Tailscale v1.78 and later applies system policy updates automatically and does not require you to restart the client. Tailscale v1.76 and earlier requires you to restart the client for system policy changes to take effect.

While many of the configuration keys listed on this page are shared between platforms, different steps are required to configure these policies on each.

## Windows

The Tailscale client for Windows reads and applies system policies stored in the Windows registry. These can be deployed using MDM solutions such as [Microsoft Intune][docs-mdm-microsoft-intune].

For more information, refer to the platform-specific documentation for [Windows][docs-windows-mdm].

## macOS and iOS / tvOS

The Tailscale clients for macOS, iOS, and tvOS read and apply system policies stored in the system user defaults. You can impose these policies by deploying a configuration profile using MDM solutions like [Microsoft Intune][docs-mdm-microsoft-intune], [Iru][docs-mdm-iru] (formerly Kandji), or [SimpleMDM][docs-mdm-simplemdm]. If you are not using server-based MDM, you can also manually install a configuration profile on target devices using Apple Configurator.

For more information, refer to the platform-specific documentation for [macOS][docs-macos-mdm] or [iOS/tvOS][docs-ios-mdm].

## Android

The Tailscale client for Android reads and applies system policies stored in the Android RestrictionsManager. This feature is available in Tailscale 1.66 or later. You can use your favorite MDM solution, such as [Google Workspace][docs-mdm-google-workspace], [Microsoft Intune][docs-mdm-microsoft-intune], or [TinyMDM][docs-mdm-tinymdm], to deploy restrictions.

For more information, refer to the platform-specific documentation for [Android][docs-android-mdm].

## Linux

The Tailscale daemon (tailscaled) for Linux reads and applies system policies stored in a JSON (or [HuJSON][xt-hujson]) file, by default located at /etc/tailscale/syspolicy.json. This feature is available in Tailscale 1.102 or later. Unlike Windows, macOS, iOS, and Android, Linux does not have a single vendor-provided MDM framework — you can deploy this policy file using whichever configuration management tool you already use, such as Ansible, Puppet, or Chef.

For more information, refer to the platform-specific documentation for [Linux][docs-linux-mdm].

## Review the system policy on a device

You can review the system policies enforced for a client using the Tailscale CLI command [tailscale syspolicy list][docs-cli-syspolicy]. The output also includes system policy errors that exist.

```shell
Name                      Origin             Value        Error
----                      ------             -----        -----
AllowIncomingConnections  Platform (Device)  never
Tailnet                   Platform (Device)  example.com
TestMenu                  Platform (Device)  show
```
