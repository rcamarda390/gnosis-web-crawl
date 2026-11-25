---
title: "Settings Sync: Troubleshoot credential-store issues"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings-sync.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Settings Sync: Troubleshoot credential-store issues."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync-4.md
---

# Settings Sync

> Source: https://code.visualstudio.com/docs/configure/settings-sync.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Settings Sync: Troubleshoot credential-store issues.

## Troubleshoot credential-store issues

On desktop, Settings Sync stores authentication information by using the operating system credential store. This section uses *keychain* as a general term for a keychain, keyring, wallet, or credential store.

If the keychain is unavailable or misconfigured, restart VS Code with the following options to generate a verbose log:

```bash
code --verbose --vmodule="*/components/os_crypt/*=1"
```

#### Windows and macOS

Windows and macOS usually do not require additional keychain configuration. If the problem continues, report the issue and include the verbose log.

#### Linux

VS Code uses Chromium to detect the desktop environment and select a keyring. Search the verbose log for OSCrypt, password storage, or selected backend messages to identify the selected keyring.

##### GNOME or Unity

If the log contains Cannot create an item in a locked collection, unlock the default keyring, which is usually named Login. You can use a keyring manager such as [Seahorse](https://wiki.gnome.org/Apps/Seahorse). The keyring must be unlocked when you sign in to the operating system.

##### KDE

Open [KWalletManager](https://apps.kde.org/kwalletmanager5/) and make sure that the default kdewallet wallet is open. If VS Code cannot connect to KWallet, try a keyring that implements the Secret Service API, as described in the next section.

##### Configure a keyring backend

To select a keyring backend manually, start VS Code with the password-store option. For example, install a keyring that implements the [Secret Service API](https://specifications.freedesktop.org/secret-service/latest/), and then run:

```bash
code --password-store="gnome-libsecret"
```

If the selected backend works, run Preferences: Configure Runtime Arguments from the Command Palette (kb(workbench.action.showCommands)) and add "password-store": "gnome-libsecret" to the argv.json file.

The password-store option supports these values:

## Troubleshoot credential-store issues (cont. 1)

* kwallet5 for KWallet 5.
* gnome-libsecret for keyrings that implement the Secret Service API, such as GNOME Keyring, KWallet, and KeePassXC.
* kwallet for older KWallet versions.
* basic for basic text encryption. This option is not recommended.

If the desktop environment or keyring is not detected, report the issue and include the verbose log.

##### Configure basic text encryption

> [!WARNING]
> Basic text encryption uses a key derived from a value hardcoded in Chromium. It provides obfuscation rather than secure encryption, and processes on your system might be able to decrypt the stored data.

If you accept this risk, run Preferences: Configure Runtime Arguments from the Command Palette (kb(workbench.action.showCommands)) and add "password-store": "basic" to the argv.json file.

## Collect logs and report an issue

Settings Sync activity is recorded in the Log (Settings Sync) output channel. Authentication activity is recorded in the Account output channel.

When you [report an issue](https://github.com/microsoft/vscode/issues/new/choose), include the relevant output channels. For credential-store problems, also include the verbose log from the previous section.

## Common questions

### Is Settings Sync the same as the Settings Sync extension?

No. The [Settings Sync extension](https://marketplace.visualstudio.com/items?itemName=Shan.code-settings-sync) by [Shan Khan](https://marketplace.visualstudio.com/publishers/Shan) uses a private GitHub Gist to share settings. It is unrelated to the built-in Settings Sync feature.

### What accounts can I use?

Settings Sync supports Microsoft and GitHub accounts. GitHub Enterprise Server accounts are not supported.

> [!NOTE]
> Settings Sync does not support [Microsoft Sovereign Cloud](https://www.microsoft.com/en-us/industry/sovereignty/cloud) accounts.

### Can I use a different backend or service?

No. Settings Sync uses a dedicated service to store data and coordinate updates. Custom backends are not supported.
