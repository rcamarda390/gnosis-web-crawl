---
title: "Customize Tailscale using system policies: Available settings (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Available settings (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-3.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Available settings (cont. 1).

## Available settings (cont. 1)

| Category              | Policy key                                                                           | Supported platforms                             |
| --------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------- |
| Exit nodes            | ExitNodeID                                | Android, iOS, Linux, macOS, Windows             |
| Organization          | ManagedByCaption                                           | Android, iOS, macOS, Windows                    |
| Organization          | ManagedByOrganizationName                           | Android, iOS, macOS, Windows                    |
| Organization          | ManagedByURL                                                 | Android, iOS, macOS, Windows                    |
| Runtime configuration | AllowIncomingConnections             | Android, iOS, Linux, macOS, tvOS, Windows       |
| Runtime configuration | AlwaysOn.Enabled                          | iOS, macOS, Windows                             |
| Runtime configuration | AlwaysOn.OverrideWithReason            | iOS, macOS, Windows                             |
| Runtime configuration | AuthBrowser.macos                      | macOS                                           |
| Runtime configuration | AuthKey                                                        | Android, iOS, Linux, macOS, tvOS, Windows       |
| Runtime configuration | DeviceSerialNumber                            | iOS, tvOS                                       |

## Available settings (cont. 2)

| Category              | Policy key                                                                           | Supported platforms                             |
| --------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------- |
| Runtime configuration | EnableDNSRegistration      | Windows                                         |
| Runtime configuration | EncryptState                                           | Linux, macOS (standalone variant only), Windows |
| Runtime configuration | ExcludedPackageNames                                 | Android                                         |
| Runtime configuration | ForceEnabled                              | Android, iOS, macOS                             |
| Runtime configuration | HideDHCP121Warnings                          | macOS                                           |
| Runtime configuration | Hostname                          | Android, iOS, Linux, macOS, tvOS, Windows       |
| Runtime configuration | IncludedPackageNames                                 | Android                                         |
| Runtime configuration | IPAddressCopiedAlertSuppressed        | macOS                                           |
| Runtime configuration | KeyExpirationNotice                       | iOS, macOS, Windows                             |
| Runtime configuration | LoginURL                                  | Android, iOS, Linux, macOS, tvOS, Windows       |
