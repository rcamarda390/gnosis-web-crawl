---
title: "Extension Marketplace: Recommended extensions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: Recommended extensions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-7.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: Recommended extensions.

## Recommended extensions

You can see a list of recommended extensions using Show Recommended Extensions, which sets the @recommended filter. Extension recommendations can either be:

* Workspace Recommendations - Recommended by other users of your current workspace.
* Other Recommendations - Recommended based on recently opened files.

See Workspace recommended extensions to learn how to contribute recommendations for other users in your project.

## Ignoring recommendations

To dismiss a recommendation, select the extension item to open the Details page and then select the Manage gear button to display the context menu. Select the Ignore Recommendation menu item. Ignored recommendations are no longer recommended to you.

Screenshot showing the option to ignore an extension recommendation.

## Workspace recommended extensions

A good set of extensions can make working with a particular workspace or programming language more productive, and you might want to share this list with your team or colleagues. You can create a recommended list of extensions for a workspace with the Extensions: Configure Recommended Extensions (Workspace Folder) command.

In a single folder workspace, the command creates an extensions.json file located in the workspace .vscode folder where you can add a list of extension identifiers in the form publisher.extension.

In a [multi-root workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md), the command opens your .code-workspace file where you can list extensions under extensions.recommendations. You can still add extension recommendations to individual folders in a multi-root workspace by using the Extensions: Configure Recommended Extensions (Workspace Folder) command.

For example, an extensions.json file can contain:

```json
{
    "recommendations": [
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode"
    ]
}
```

This example recommends a linter extension and a code formatter extension.

An extension is identified using its publisher identifier and extension identifier publisher.extension. You can see the name on the extension's detail page. VS Code provides auto-completion for installed extensions inside these files.

VS Code prompts a user to install the recommended extensions when a workspace is opened for the first time. The user can also review the list with the Extensions: Show Recommended Extensions command.

Screenshot showing the prompt to install workspace-recommended extensions.

## Configuring extensions

VS Code extensions might have very different configurations and requirements. Some extensions contribute [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) to VS Code, which can be modified in the Settings editor. Other extensions might have their own configuration files. Extensions might also require installation and setup of additional components like compilers, debuggers, and command-line tools. Consult the extension's README (visible in the Extensions view details page) or go to the extension page on the [Visual Studio Marketplace](https://marketplace.visualstudio.com/VSCode) by selecting the extension name in the details page. Many extensions are open source and have a link to their repository on their Marketplace page.

## Command line extension management

To make it easier to automate and configure VS Code, it is possible to list, install, and uninstall extensions from the [command line](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md). When identifying an extension, provide the full name of the form publisher.extension, for example ms-python.python.

For example, use these commands:

* code --list-extensions: List installed extensions.
* code --list-extensions --show-versions: Include the version of each installed extension.
* code --install-extension ms-python.python: Install an extension by its ID.
* code --uninstall-extension ms-python.python: Uninstall an extension by its ID.
* code --extensions-dir <directory>: Set the root path for extensions.

You can see the extension ID on the extension details page under the Marketplace Info.

Screenshot showing the extension identifier on the extension details page.
