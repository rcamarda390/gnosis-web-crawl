---
title: "Use extensions in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Use extensions in Visual Studio Code."
relates_to:
---

# Use extensions in Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/extensions/extensions.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Use extensions in Visual Studio Code.

Visual Studio Code extensions let you add languages, debuggers, and tools to your installation to support your development workflow. When you use VS Code, you can install extensions directly from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode) and take advantage of automatic updates to always have the latest features. In this article, you learn how to browse and install extensions in VS Code.

The Visual Studio Marketplace hosts thousands of extensions across a wide range of categories. To protect you from malicious extensions, it employs several mechanisms, like publisher trust, malware scanning, and more. Learn more about [extension runtime security](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md).

## Browse extensions

The Extensions view in VS Code enables you to browse and install extensions from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode).

To browse the extension Marketplace from within VS Code:

1. Open the Extensions view by selecting the Extensions icon in the Activity Bar, or use the kb(workbench.view.extensions) keyboard shortcut.

Screenshot of the Extensions view, filtered by 'todo', highlighting the Activity Bar icon.

1. Optionally, search for an extension by using the search box or use one of the filters. For example, to filter by extension category.

1. Select an extension to view its details, such as its description, publisher, install count, user rating, and more.

## Install a VS Code extension

You can install an extension directly from the Extensions view in VS Code. Alternatively, you can install an extension from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode) website.

1. Open the Extensions view (kb(workbench.view.extensions)).
1. Select the Install button on the extension's tile.

Screenshot of the Extensions view, highlighting the install button.

1. You can also select the Install button on the extension's details view.

> [!TIP]
> If you have to switch between different technology stacks, use [VS Code profiles](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) to only install the extensions you need for a given workload. For example, you can install extensions for web development in one profile and extensions for data science in another profile.

## Open extension settings

Extensions can also contribute settings to VS Code. Use the [Settings editor](https://code.visualstudio.com/docs/getstarted/personalize-vscode.md#configure-settings) to view and modify these settings like you would for other settings in VS Code.

1. Open the Settings editor via the File > Preferences > Settings menu or use the kb(workbench.action.openSettings) keyboard shortcut.
1. In the settings tree view, select Extensions, and then select the specific extension to see its settings.

Screenshot of the Settings view, showing the settings of the GitHub Pull Requests extension, highlighting the Extensions entry in the tree view.

## Uninstall a VS Code extension

You can uninstall an extension from the Extensions view in VS Code. If you want to temporarily disable an extension, you might choose to disable the extension instead of uninstalling it.

1. Open the Extensions view (kb(workbench.view.extensions)).
1. Select the gear icon or right-click on the extension's tile, and then select Uninstall.

## Next steps

* [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md): learn more about recommended extensions, pre-release extensions, or installing extensions from the command-line.
* [Extension runtime security](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md): learn more about how VS Code protects you from malicious extensions.
* [VS Code extension development](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md): create and publish your own extension for VS Code.
* [VS Code Quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md): discover the key features of VS Code with a step-by-step guide.
* [Version control](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview.md): learn how to set up version control with Git in VS Code.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md): configure debugging for your project.
