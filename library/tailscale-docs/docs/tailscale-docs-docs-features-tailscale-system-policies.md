---
title: "Customize Tailscale using system policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-2.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies.

Last validated Sep 29, 2026

> Note: System policies are available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

This page contains a list of policies observed by the Tailscale client. You might find these policies useful if you are a system administrator deploying Tailscale in a corporate environment, using a solution like mobile device management (MDM).

Setting these policies can improve the user experience for your users. For instance, you can hide UI items that might be confusing to less tech-savvy individuals in your organization. You can also enforce settings to improve your security posture.

If you need help using any of the settings listed in this document, or would like to suggest any new policies, contact our support or sales teams.

## Available settings

| Category              | Policy key                                                                           | Supported platforms                             |
| --------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------- |
| Auto update           | ApplyUpdates                               | macOS (standalone variant only)                 |
| Auto update           | CheckUpdates                           | Windows                                         |
| Auto update           | InstallUpdates                           | Windows                                         |
| Auto update           | SUAutomaticallyUpdate                      | macOS (standalone variant only)                 |
| Auto update           | SUEnableAutomaticChecks                  | macOS (standalone variant only)                 |
| Auto update           | UnstableUpdates                          | macOS (standalone variant only)                 |
| Exit nodes            | AdvertiseExitNode                                          | Android, Linux, macOS, tvOS, Windows            |
| Exit nodes            | AllowedSuggestedExitNodes                    | iOS, Linux, macOS, Windows                      |
| Exit nodes            | ExitNode.AllowOverride                   | Linux, macOS, Windows                           |
| Exit nodes            | ExitNodeAllowLANAccess | Android, iOS, Linux, macOS, Windows             |
