---
title: "macOS and iOS shortcuts: Tailnet management"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/mac-ios-shortcuts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use macOS and iOS shortcuts: Tailnet management."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-mac-ios-shortcuts.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-mac-ios-shortcuts-3.md
---

# macOS and iOS shortcuts

> Source: https://tailscale.com/docs/features/mac-ios-shortcuts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use macOS and iOS shortcuts: Tailnet management.

## Tailnet management

The following Tailscale actions let you manage your tailnet:

* [Connect][ar-connect]
* [Disconnect][ar-disconnect]
* [Get Status][ar-get-status]
* [Set Tailscale DNS][ar-set-tailscale-dns]
* [Toggle][ar-toggle]

#### Connect

Connect your device to your tailnet.

#### Disconnect

Disconnect your device from your tailnet.

#### Get Status

Retrieve status information about the Tailscale client. It returns the following values:

* Connected (boolean): Whether the device is connected to a tailnet.
* Account Name (string): The Tailscale username (such as alice@example.com).
* Using Exit Node (boolean): Whether the device currently uses an exit node.
* Exit Node Name (string): The name of the exit node.

#### Set Tailscale DNS

Modify whether your device uses [Tailscale DNS][docs-dns]. You can use this action to:

* Turn on Tailscale DNS.
* Turn off Tailscale DNS.
* Toggle using Tailscale DNS (the result varies depending on the status when the action runs).

#### Toggle

Toggle the connection status of your device. You can use this action to connect to or disconnect from your tailnet. After the action runs, it returns either Yes or No to indicate whether the device is connected (Yes) or disconnected (No).

## Switch accounts

This example shows how to create a [macOS shortcut][xt-mac-shortcuts] that switches between Tailscale accounts. The example uses the [Get Status][ar-get-status] and the [Switch Account][ar-switch-accounts] actions.

1. In the Shortcuts app, select File and then select New Shortcut.
2. Select Shortcut Name and provide a name, such as Switch Tailscale user.
3. In the right-hand panel, select Apps.
4. Search for or scroll to the Tailscale app and select it.
5. Drag the Get Status action to the shortcut editor.
6. In the right-hand panel, search for the If action, and drag the If action to the shortcut editor and place it below the Get status statement. You can also find the If action by selecting Categories, Scripting, and then Control Flow.
7. For the If statement, select Status and choose the Tailscale Account Name variable.
8. Select Condition, select Is, and then select Text. Enter a user account, such as alice@example.com.
9. From the right-hand panel, drag the Switch Account action to the shortcut editor, and place it below the If statement but above the Otherwise statement.
10. For the Switch account to statement, select account name. For the value, use a different user account, such as alice@gmail.com.
11. From the right-hand panel, drag another Switch Account action to the shortcut editor, and place it below the Otherwise statement but above the End if statement.
12. Edit this Switch account to statement to use the original user account value, alice@example.com.
13. Test your shortcut by selecting the Run icon at the top of the shortcut editor.

You can access and run the shortcut you created in the Shortcuts app All Shortcuts folder. You can also add the shortcut to the Menu Bar folder, which makes the shortcut appear in the macOS taskbar.
