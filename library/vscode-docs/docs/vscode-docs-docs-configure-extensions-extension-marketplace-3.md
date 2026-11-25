---
title: "Extension Marketplace: Install from a VSIX"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: Install from a VSIX."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-4.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: Install from a VSIX.

## Install from a VSIX

You can manually install a VS Code extension packaged in a .vsix file. Select Install from VSIX in the Extensions view command dropdown, or run Extensions: Install from VSIX in the Command Palette, and choose the .vsix file.

You can also install using the VS Code --install-extension command-line switch providing the path to the .vsix file.

```bash
code --install-extension myextension.vsix
```

You can provide --install-extension multiple times on the command line to install multiple extensions at once.

> [!NOTE]
> When you install an extension via VSIX, auto update for that extension is disabled by default.

If you'd like to learn more about packaging and publishing extensions, see our [Publishing Extensions](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) article in the Extension API.

## Manage extensions

VS Code makes it easy to manage your extensions. You can install, disable, update, and uninstall extensions through the Extensions view, the Command Palette (commands have the Extensions: prefix) or command-line switches.

## List installed extensions

By default, the Extensions view shows the extensions you currently have installed, and all extensions that are recommended for you. You can use the Extensions: Focus on Installed View command, available in the Command Palette (kb(workbench.action.showCommands)) or in the More Actions (...) dropdown menu > Views > Installed, to clear any text in the search box and show the list of all installed extensions, which includes those that have been disabled.

## Uninstall an extension

To uninstall an extension, select the Manage gear button at the right of an extension entry and then choose Uninstall from the dropdown menu. This uninstalls the extension and prompts you to restart the extension host (Restart Extensions).

Screenshot showing the option to uninstall an extension from the Manage gear button menu.

## Disable an extension

If you don't want to permanently remove an extension, you can instead temporarily disable the extension by selecting the gear button at the right of an extension entry. You can disable an extension globally or only for your current Workspace. You're prompted to restart the extension host (Restart Extensions) after you disable an extension.

If you want to quickly disable all installed extensions, there is a Disable All Installed Extensions command in the Command Palette and More Actions (...) dropdown menu.

Extensions remain disabled for all VS Code sessions until you re-enable them.

## Enable an extension

If you have disabled an extension, it's in the Disabled section of the list and marked *Disabled*. You can re-enable it with the Enable or Enable (Workspace) commands in the dropdown menu.

Screenshot showing the option to enable a disabled extension.

There is also an Enable All Extensions command in the More Actions (...) dropdown menu.
