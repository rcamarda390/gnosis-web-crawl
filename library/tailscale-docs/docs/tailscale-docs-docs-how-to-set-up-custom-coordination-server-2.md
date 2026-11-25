---
title: "Configure Tailscale clients to use a custom coordination server: Remove a custom coordination server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/set-up-custom-coordination-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Configure Tailscale clients to use a custom coordination server: Remove a custom coordination server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-custom-coordination-server.md
---

# Configure Tailscale clients to use a custom coordination server

> Source: https://tailscale.com/docs/how-to/set-up-custom-coordination-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure Tailscale clients to use a custom coordination server: Remove a custom coordination server.

## Remove a custom coordination server

#### macOS

To remove a custom coordination server account using the Tailscale user interface:

1. Select the Tailscale icon in the macOS menu bar.
2. Choose Settings from the menu.
3. Select the Accounts tab.
4. Select the custom coordination server account.
5. Log out of the account.

Alternatively, use the Tailscale CLI:

```shell
tailscale logout
```

#### Windows

If you authenticated to the custom coordination server using the Tailscale CLI, run:

```powershell
tailscale logout
```

If you configured the custom coordination server using the LoginURL registry value, remove the value from the applicable registry path:

```text
HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Tailscale
```

or:

```text
HKEY_CURRENT_USER\SOFTWARE\Policies\Tailscale
```

If an MDM solution manages the LoginURL value, remove or update the policy using that solution instead. Otherwise, the policy might be applied again.

#### Linux

To log out of the custom coordination server, run:

```shell
tailscale logout
```

If you need to completely reset the locally stored Tailscale state:

1. Stop tailscaled.

   ```shell
   sudo systemctl stop tailscaled
   ```

2. Remove the state file.

   ```shell
   sudo rm /var/lib/tailscale/tailscaled.state
   ```

3. Start tailscaled.

   ```shell
   sudo systemctl start tailscaled
   ```

> Warning:
>
> Removing the tailscaled state file deletes the locally stored Tailscale state for the device. Use this procedure only when logging out doesn't reset the client as needed.

#### iOS

1. Tap the user profile icon in the top-right corner of the Tailscale app to open Settings.
2. Tap the active account details to open the account switcher.
3. Press and hold the custom coordination server account you want to remove.
4. Confirm that you want to remove the account.

> Note:
>
> Pressing and holding the account lets you remove the profile even if the custom coordination server is offline or unreachable and the normal logout process fails.

#### Android

## Remove a custom coordination server (cont. 1)

1. Tap the user profile icon in the top-right corner of the Tailscale app to open Settings.
2. Tap the active account name.
3. Tap Log out.

If the custom coordination server is offline or unreachable and you cannot log out, clear the Tailscale app's stored data from the Android system settings. The exact menu names can vary by Android version and device, but you can typically find this option under Settings > Apps > Tailscale > Storage.

> Warning:
>
> Clearing the Tailscale app's stored data resets its local client state.

#### tvOS

1. Open the tvOS Settings app.
2. Select Apps.
3. Select Tailscale.
4. Select URL under Alternate coordination server URL.
5. Clear the text field and select Done.
6. Return to the Tailscale app and sign in using the standard coordination server.

[bl-headscale]: /blog/opensource#the-open-source-coordination-server

[docs-deploy-tailscale-windows-mdm-registry]: /docs/integrations/mdm/windows-mdm#registry-values

[docs-macos-variants]: /docs/concepts/macos-variants
