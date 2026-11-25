---
title: "Extension Marketplace"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-2.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace.

Extensions add languages, debuggers, and tools to Visual Studio Code to support your development workflow. Learn how to find, install, and manage extensions from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/VSCode).

## Browse for extensions

You can browse and install extensions from within VS Code. Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (kb(workbench.view.extensions)).

Screenshot showing the Extensions icon in the Activity Bar.

The Extensions view shows a list of the most popular VS Code extensions on the [Visual Studio Marketplace](https://marketplace.visualstudio.com/VSCode).

Screenshot showing popular extensions listed in the Extensions view.

Each extension in the list includes a brief description, the publisher, the download count, and a five-star rating. Select an extension item to display its details page, where you can learn more.

> [!NOTE]
> If your computer's Internet access goes through a proxy server, you need to configure the proxy server. See [Proxy server support](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md) for details.

## Search for an extension

Clear the Search box at the top of the Extensions view and type the name of the extension, tool, or programming language you're looking for.

For example, typing 'python' brings up a list of Python language extensions:

Screenshot showing Python extensions listed after searching for python in the Extensions view.

If you know the exact identifier for an extension you're looking for, you can use the @id: prefix, for example @id:vue.volar. You can also narrow or order the results with the filter and sort commands.

## Extension details

On the extension details page, you can read the extension's README and review the extension's:

* Feature Contributions - The extension's additions to VS Code such as settings, commands and keyboard shortcuts, language grammars, and debuggers.
* Changelog - The extension repository CHANGELOG if available.
* Dependencies - Lists if the extension depends on any other extensions.

Screenshot showing an extension's feature contributions on its details page.

If an extension is an Extension Pack, the Extension Pack section displays which extensions are installed when you install the pack. [Extension Packs](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md) bundle separate extensions together so they can be easily installed at one time.

Screenshot showing the extensions bundled in the Azure Tools extension pack.

## Install an extension

To install an extension, select the Install button. After the installation completes, the Install button changes to the Manage gear button.

> [!IMPORTANT]
> Extensions have the same permissions as VS Code itself. As of VS Code release 1.97, when you first install an extension from a third-party publisher, VS Code shows a dialog prompting you to confirm that you trust the extension publisher. Get more information about [extension runtime security](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md) and how to protect yourself from malicious extensions.

If you want to install a specific version of an extension, right-click the extension and select Install Another Version. You can then select a version from the available list.

When [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) is enabled, you can share your VS Code configurations, such as extensions, across your machines. To install an extension and not sync it across your machines, right-click the extension and select Install (Do not Sync).
