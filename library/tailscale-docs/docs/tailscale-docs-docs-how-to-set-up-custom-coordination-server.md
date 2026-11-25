---
title: "Configure Tailscale clients to use a custom coordination server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/set-up-custom-coordination-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Configure Tailscale clients to use a custom coordination server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-custom-coordination-server-2.md
---

# Configure Tailscale clients to use a custom coordination server

> Source: https://tailscale.com/docs/how-to/set-up-custom-coordination-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure Tailscale clients to use a custom coordination server.

Last validated Sep 21, 2026

The Tailscale clients let you specify a custom coordination server URL instead of the default https://controlplane.tailscale.com server. If you are using a self-managed deployment of [Headscale][bl-headscale] as your coordination server, use your Headscale instance's URL.

## Add a custom coordination server

#### macOS

If you're using the [App Store or Standalone variants][docs-macos-variants] of the Tailscale client, you can add a custom coordination server URL in the Tailscale user interface:

> Note:
>
> The following instructions only work when at least one other tailnet has been authenticated in the client. If no other tailnets have been added to the device, use the Tailscale CLI instructions instead.

1. Select the Tailscale icon in the macOS menu bar.
2. Choose Settings from the menu.
3. Select the Accounts tab.
4. Select the down arrow in the lower-left corner of the window.
5. Enter your custom coordination server URL and select Add account.

Alternatively, to sign in with a custom coordination server URL from the Tailscale CLI, run the following command. Replace <URL> with your custom coordination server URL.

```shell
tailscale login --login-server=<URL>
```

#### Windows

The Tailscale user interface for Windows doesn't support adding a custom coordination server URL. You can use the Tailscale CLI or edit registry settings instead.

To sign in with a custom coordination server URL from the Tailscale CLI, run the following command. Replace <URL> with your custom coordination server URL.

```powershell
tailscale login --login-server=<URL>
```

For more information, refer to [Deploy Tailscale on Windows using MDM][docs-deploy-tailscale-windows-mdm-registry] to use a custom coordination server URL by editing the LoginURL registry value. An MDM solution is not required. You can also edit the registry value directly.

#### Linux

Run the following command to authenticate to a custom coordination server. Replace <URL> with your custom coordination server URL.

```shell
tailscale login --login-server=<URL>
```

#### iOS

## Add a custom coordination server (cont. 1)

1. Tap the user profile icon in the top-right corner of the Tailscale app to open Settings.
2. If you are not signed in to any other tailnets, tap Log in. Otherwise, tap the signed-in user.
3. Tap the  menu in the top-right corner, then select Use a custom coordination server.
4. Enter the custom coordination server URL and tap Log in.

#### Android

1. Tap the user profile icon in the top-right corner of the Tailscale app to open Settings.
2. If you are not signed in to any other tailnets, tap Log in. Otherwise, tap the signed-in user.
3. Tap the  menu in the top-right corner, then select Use an alternate server.
4. Enter the custom coordination server URL and tap Log in.

#### tvOS

1. Open the tvOS Settings app.
2. Select Apps.
3. Select Tailscale.
4. Select URL under Alternate coordination server URL.
5. Enter the custom coordination server URL and select Done.
6. Return to the Tailscale app and sign in.
