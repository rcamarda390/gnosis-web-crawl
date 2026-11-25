---
title: "Secure node state storage: Recover from TPM failures"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/secure-node-state-storage.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Secure node state storage: Recover from TPM failures."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-secure-node-state-storage.md
---

# Secure node state storage

> Source: https://tailscale.com/docs/features/secure-node-state-storage.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure node state storage: Recover from TPM failures.

## Recover from TPM failures

On [Linux and Windows][bl-encrypting-data-windowslinux], the Tailscale client
encrypts the node state file with a TPM device. To read or modify the state
file, Tailscale has to decrypt it with the exact same TPM device.

In some uncommon situations the TPM device can get reset or disappear entirely,
usually due to a bad firmware update or hardware failure. When this happens,
Tailscale is unable to decrypt the state file, which causes the client to fail
to start.

You can verify that this is the reason for Tailscale not running by looking for
errors containing failed to unseal state file in the [client
logs][docs-client-logs].

If you are unable to determine why the TPM device is misbehaving and fix it, the
only remaining solution is to reset the node state and register it again.

1. [Remove the old device][docs-remove-device] from the admin console.

2. Remove the node state files.

   #### Windows

   Remove the following directories:

   ```powershell
   C:\ProgramData\Tailscale
   C:\Users\%USERNAME%\AppData\Local\Tailscale
   ```

   #### Linux

   Remove the state file (requires sudo):

   ```shell
   /var/lib/tailscale/tailscaled.state
   ```

3. Follow the usual login flow to register the node again.

## Limitations

* If secure node state storage is enabled on a Linux or Windows
  device without TPM 2.0 support, Tailscale will fail to start.
* Enabling secure node state storage can only be done using system policies or CLI flags, not through the graphical settings screen.

[ar-platform-support]: #platform-support

[bl-encrypting-data-windowslinux]: /blog/encrypting-data-at-rest#windowslinux

[co-changelog-1.86]: /changelog#2025-07-24

[docs-client-logs]: /docs/features/logging#client-logs

[docs-device-posture-attributes]: /docs/features/device-posture/postures-and-attributes#device-posture-attributes

[docs-mac-variant-standalone]: /docs/concepts/macos-variants#standalone-variant

[docs-mdm-key-encrypt-state]: /docs/features/tailscale-system-policies#encrypt-node-state-file

[docs-mdm-macos]: /docs/integrations/mdm/mac

[docs-mdm-windows]: /docs/integrations/mdm/windows-mdm

[docs-node-keys]: /docs/concepts/node-keys

[docs-remove-device]: /docs/features/access-control/device-management/how-to/remove

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscaled-flags]: /docs/reference/tailscaled#flags-to-tailscaled

[docs-tailscaled-stop-and-start]: /docs/reference/tailscaled#stopping-and-starting-tailscaled

[xt-android-encryptedsharedpreferences]: https://developer.android.com/reference/androidx/security/crypto/EncryptedSharedPreferences

[xt-apple-keychain]: https://support.apple.com/guide/keychain-access/what-is-keychain-access-kyca1083/mac

[xt-trusted-platform-module]: https://en.wikipedia.org/wiki/Trusted_Platform_Module
