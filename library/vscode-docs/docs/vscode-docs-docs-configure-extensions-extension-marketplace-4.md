---
title: "Extension Marketplace: Extension auto-update"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: Extension auto-update."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-5.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: Extension auto-update.

## Extension auto-update

VS Code checks for extension updates and installs them automatically. After an update, you are prompted to restart the extension host (Restart Extensions).

If you'd rather update your extensions manually, you can disable auto-update with the Disable Auto Update for Extensions command or the corresponding action in the Extensions view. You can also configure the setting(extensions.autoUpdate) setting. Use the Enable Auto Update for Extensions command to re-enable auto update.

When auto-update is enabled, VS Code updates only enabled extensions. Disabled extensions are not updated automatically and update the next time you enable them.

Screenshot of the Extensions context menu with the Disable Auto Update for Extensions action.

You can also configure auto update for individual extensions by right-clicking on an extension and toggling the Auto Update item.

By default, VS Code waits a short time after an update is published before it installs the update automatically. Use the setting(extensions.autoUpdateDelay) setting to configure the delay, in hours. The default value is 12 hours. Set the value to 0 to install updates as soon as they are published. This delay only applies when auto-update is on. To update an extension immediately, select the Update button for the extension, which bypasses the delay.

If you don't want VS Code to even check for updates, you can set the setting(extensions.autoCheckUpdates) setting to false.

> [!NOTE]
> Administrators can centrally manage the setting(extensions.autoUpdate) and setting(extensions.autoUpdateDelay) settings with [enterprise policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

## Update an extension manually

If you have extensions auto-update disabled, you can quickly look for extension updates by using the Show Extension Updates command, which uses the @updates filter. This displays any available updates for your currently installed extensions.

Select the Update button for the outdated extension. The update installs, and you're prompted to restart the extension host (Restart Extensions). You can also update all your outdated extensions at one time with the Update All Extensions command.

If you also have automatic checking for updates disabled, you can use the Check for Extension Updates command to check which of your extensions can be updated.
