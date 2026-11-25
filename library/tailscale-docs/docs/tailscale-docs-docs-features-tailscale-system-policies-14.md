---
title: "Customize Tailscale using system policies: Change the visibility of UI items (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-system-policies.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Customize Tailscale using system policies: Change the visibility of UI items (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-system-policies-13.md
---

# Customize Tailscale using system policies

> Source: https://tailscale.com/docs/features/tailscale-system-policies.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize Tailscale using system policies: Change the visibility of UI items (cont. 2).

## Change the visibility of UI items (cont. 2)

* Supported platforms: macOS, Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50

#### Hide the update menu

The UpdateMenu policy can be used to show or hide the Update Tailscale menu option on Windows, and Update Available options on macOS and iOS.

* Supported platforms: iOS, macOS (standalone variant only), Windows

* Possible values: show, hide

* Added in Tailscale versions: 1.50 (Windows), 1.56 (macOS \[Standalone variant only], iOS)

#### Hide the VPN On Demand menu item

The VPNOnDemandSettings policy can be used to show or hide the VPN On Demand menu item. You might want to use this setting if you're deploying your own VPN configuration profile for Tailscale, and you don't want your users to interact with the on-demand VPN configuration you set up for them.

* Supported platforms: iOS, macOS

* Possible values: show, hide

* Added in Tailscale versions: 1.52

#### Hide the macOS dock icon after all windows close

The Tailscale dock icon on macOS appears whenever an application window exists. By default, Tailscale leaves an icon in the dock to support quickly reopening the main application window. The HideDockIcon policy can be set to true to prevent this behavior and hide the dock icon after all windows close.

* Supported platforms: macOS

* Possible values: Boolean

* Added in Tailscale versions: 1.94

[ar-always-connected]: #set-tailscale-to-always-be-connected

[ar-disconnect-reason]: #set-a-required-reason-for-disconnection

[ar-exit-node-allowed]: #suggest-allowed-forced-exit-nodes

[ar-exit-node-force-use]: #force-an-exit-node-to-always-be-used

[ar-posture-checking]: #enable-gathering-device-posture-data

[ar-reconnect-timer]: #set-a-reconnection-timer

[bl-key-management]: /blog/tailscale-key-management

[bl-tunnelvision]: /blog/tunnelvision-analysis

[docs-access-control]: /docs/features/access-control

[docs-android-app-split-tunneling]: /docs/features/client/android-app-split-tunneling

## Change the visibility of UI items (cont. 3)

[docs-android-mdm]: /docs/integrations/mdm/android

[docs-api]: /docs/reference/tailscale-api

[docs-auth-keys-revoke]: /docs/features/access-control/auth-keys#revoke-an-auth-key

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-cli-down]: /docs/reference/tailscale-cli#down

[docs-cli-exit-node]: /docs/reference/tailscale-cli#exit-node

[docs-cli-set]: /docs/reference/tailscale-cli#set

[docs-cli-syspolicy]: /docs/reference/tailscale-cli#syspolicy

[docs-device-posture]: /docs/features/device-posture

[docs-exit-node-local-network-access]: /docs/features/exit-nodes/use#local-network-access

[docs-exit-nodes-use-exit-node]: /docs/features/exit-nodes/use

[docs-ios-mdm]: /docs/integrations/mdm/ios

[docs-linux-mdm]: /docs/integrations/mdm/linux

[docs-macos-mdm]: /docs/integrations/mdm/mac

[docs-mdm-google-workspace]: /docs/integrations/mdm/google-workspace

[docs-mdm-iru]: /docs/integrations/mdm/iru

[docs-mdm-microsoft-intune]: /docs/integrations/mdm/microsoft-intune

[docs-mdm-simplemdm]: /docs/integrations/mdm/simplemdm

[docs-mdm-tinymdm]: /docs/integrations/mdm/tinymdm

[docs-tags]: /docs/features/tags

[docs-tailnet-name-tailnet-id]: /docs/concepts/tailnet-name#tailnet-id

[docs-troubleshooting-debug]: /docs/reference/debug-menu

[docs-windows-mdm]: /docs/integrations/mdm/windows-mdm

[xt-hujson]: https://github.com/tailscale/hujson
