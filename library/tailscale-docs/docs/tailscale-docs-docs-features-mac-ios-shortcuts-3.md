---
title: "macOS and iOS shortcuts: Connect to your tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/mac-ios-shortcuts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use macOS and iOS shortcuts: Connect to your tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-mac-ios-shortcuts.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-mac-ios-shortcuts-2.md
---

# macOS and iOS shortcuts

> Source: https://tailscale.com/docs/features/mac-ios-shortcuts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use macOS and iOS shortcuts: Connect to your tailnet.

## Connect to your tailnet

This example shows how to create an [iOS shortcut][xt-ios-shortcuts] that automatically connects your device to your tailnet when your devices joins a specific Wi-Fi network. The example uses the [Connect][ar-connect] action.

In this example, the Wi-Fi network name is *PangoLAN*.

1. Launch the Shortcuts app, then select Automation.
2. Select the ＋, then select Create Personal Automation.
3. From the Wi-Fi category, choose the "PangoLAN" network.
4. Select Next.
5. Select Add Action.
6. From the Tailscale app group, select the Connect action.
7. Select Next.
8. Select Done.

[ar-connect]: #connect

[ar-disconnect]: #disconnect

[ar-find-accounts]: #find-accounts

[ar-find-devices]: #find-devices

[ar-get-status]: #get-status

[ar-ping-devices]: #ping-devices

[ar-send-files]: #send-file

[ar-set-tailscale-dns]: #set-tailscale-dns

[ar-stop-using-exit-node]: #stop-using-exit-node

[ar-switch-accounts]: #switch-accounts

[ar-toggle]: #toggle

[ar-use-exit-node]: #use-exit-node

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-fast-user-switching]: /docs/features/client/fast-user-switching

[docs-machine-names]: /docs/concepts/machine-names

[docs-magicdns]: /docs/features/magicdns

[docs-taildrop]: /docs/features/taildrop

[docs-tailscale-ip-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-tailscale-ping]: /docs/reference/tailscale-cli#ping

[xt-ios-shortcuts]: https://support.apple.com/guide/shortcuts/welcome/ios

[xt-mac-shortcuts]: https://support.apple.com/guide/shortcuts-mac/welcome/mac
