---
title: "Extension Marketplace: Where are extensions installed?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: Where are extensions installed?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-8.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: Where are extensions installed?.

## Where are extensions installed?

Extensions are installed in a per-user extensions folder. Depending on your platform, the location is in the following folder:

* Windows %USERPROFILE%\.vscode\extensions
* macOS ~/.vscode/extensions
* Linux ~/.vscode/extensions

You can change the location by launching VS Code with the --extensions-dir <dir> command-line [option](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

Alternatively, you can set the VSCODE_EXTENSIONS environment variable to a location where you want to install extensions. This is useful in an enterprise environment where you want to centrally manage where extensions are installed on user machines.

## Whenever I try to install any extension, I get a connect ETIMEDOUT error

You might see this error if your machine is going through a proxy server to access the Internet. See the [Proxy server support](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md) section in the setup topic for details.

## Can I download an extension directly from the Marketplace?

Some users prefer to download an extension once from the Marketplace and then install it to multiple VS Code instances from a local share. This is useful when there are connectivity concerns or if your development team wants to use a fixed set of extensions.

To download an extension, search for it in the Extensions view, right-click an extension from the results, and select Download VSIX or Download Specific Version VSIX.

## Can I stop VS Code from providing extension recommendations?

To hide the Recommended view, open the Extensions view More Actions (...) menu and turn off Recommended under Views. To stop recommendation notifications, set setting(extensions.ignoreRecommendations) to true.

You can still use the Show Recommended Extensions command to see recommendations.

## Can I trust extensions from the Marketplace?

The Visual Studio Marketplace employs several measures to protect you from malicious extensions and you can also perform various steps to determine if an extension is reliable before installing it. See [Extension runtime security](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md) to learn how VS Code confirms that you trust an extension's publisher before installing it and how to protect yourself from malicious extensions.

## Can I host extensions internally for my organization?

Yes, see the [Private Marketplace for Extensions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md).

## The extension signature cannot be verified by VS Code

The Visual Studio Marketplace signs all extensions when they are published. VS Code verifies this signature when you install an extension to check the integrity and the source of the extension package.

> [!IMPORTANT]
> When you install an extension, you might see the following error message: Cannot install extension because Visual Studio Code cannot verify the extension signature. This error can have a variety of causes. If you encounter this error, exercise caution before deciding to install anyway. Disable extension signature verification with the setting(extensions.verifySignature) setting.

#### Package integrity issues

For package integrity issues, contact the [Visual Studio Marketplace team](mailto:vsmarketplace@microsoft.com?subject=Extension%20Signature%20Verification%20Issue) to report the issue. Make sure to include the extension ID. The following list provides error codes related to package integrity issues:

```text
PackageIntegrityCheckFailed
SignatureIsInvalid
SignatureManifestIsInvalid
SignatureIntegrityCheckFailed
EntryIsMissing
EntryIsTampered
Untrusted
CertificateRevoked
SignatureIsNotValid
SignatureArchiveHasTooManyEntries
NotSigned
```

#### Other issues

For other issues like an unsupported environment or unknown reasons, [report an issue](https://github.com/microsoft/vscode/issues/new) with VS Code by providing all necessary information and including the shared log: kb(workbench.action.showCommands) > Open View... > Shared.
