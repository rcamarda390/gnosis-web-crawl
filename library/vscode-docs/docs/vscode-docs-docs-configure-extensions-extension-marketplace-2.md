---
title: "Extension Marketplace: Find and install an extension"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: Find and install an extension."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-3.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: Find and install an extension.

## Find and install an extension

For example, install the popular [TODO Highlight](https://marketplace.visualstudio.com/items?itemName=wayou.vscode-todo-highlight) extension. This extension highlights text like 'TODO:' and 'FIXME:' in your source code so you can quickly find undone sections.

Screenshot showing the TODO Highlight extension highlighting TODO comments in the editor.

In the Extensions view (kb(workbench.view.extensions)), type 'todo' in the search box to filter the VS Marketplace offerings to extensions with 'todo' in the title or metadata. The TODO Highlight extension appears in the list.

Screenshot showing search results for todo in the Extensions view.

An extension is uniquely identified by its publisher and extension IDs. Selecting the TODO Highlight extension opens the Extension details page, where you can find the extension ID, in this case, wayou.vscode-todo-highlight. Knowing the extension ID can be helpful if there are several similarly named extensions.

Screenshot showing the TODO Highlight extension details page with the extension ID highlighted.

Select the Install button, and VS Code downloads and installs the extension from the VS Marketplace. After the installation completes, the Install button is replaced with a Manage gear button.

Screenshot showing the Manage gear button after an extension installs.

To see the TODO Highlight extension in action, open any source code file and add the text 'TODO:'. The editor highlights the text.

The TODO Highlight extension contributes the commands, TODO-Highlight: List highlighted annotations and TODO-Highlight: Toggle highlight, that you can find in the Command Palette (kb(workbench.action.showCommands)). The TODO-Highlight: Toggle highlight command lets you quickly disable or enable highlighting.

Screenshot showing the TODO Highlight commands in the Command Palette.

## Find and install an extension (cont. 1)

The extension also provides settings for tuning its behavior, which you can find in the Settings editor (kb(workbench.action.openSettings)). For example, you might want the text search to be case insensitive and you can uncheck the Todohighlight: Is Case Sensitive setting.

Screenshot showing the TODO Highlight settings in the Settings editor.

If an extension doesn't provide the functionality you want, you can always Uninstall the extension from the Manage button context menu.

Screenshot showing the Uninstall option for the TODO Highlight extension.

This walkthrough shows one example of how to install and use an extension. The Visual Studio Marketplace has thousands of extensions supporting hundreds of programming languages and tasks. Options range from full-featured language support for [Java](https://marketplace.visualstudio.com/items?itemName=redhat.java), [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python), [Go](https://marketplace.visualstudio.com/items?itemName=golang.Go), and [C++](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools), to simple extensions that [create GUIDs](https://marketplace.visualstudio.com/items?itemName=nwallace.createGUID), change the [color theme](https://marketplace.visualstudio.com/items?itemName=PKief.material-icon-theme), or add [virtual pets](https://marketplace.visualstudio.com/items?itemName=tonybaloney.vscode-pets) to the editor.

## Install a pre-release extension version

An extension publisher might provide a pre-release version of an extension. To install a pre-release version, select the dropdown on the Install button and select Install Pre-Release Version.

Screenshot showing the Install Pre-Release Version option in the Install button dropdown.
