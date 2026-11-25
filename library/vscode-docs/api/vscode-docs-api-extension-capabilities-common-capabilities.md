---
title: "Common Capabilities"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-capabilities/common-capabilities.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Common Capabilities."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-common-capabilities-2.md
---

# Common Capabilities

> Source: https://code.visualstudio.com/api/extension-capabilities/common-capabilities.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Common Capabilities.

Common Capabilities are important building blocks for your extensions. Almost all extensions use some of these functionalities. Here is how you can take advantage of them.

## Command

Command is central to how VS Code works. You open the Command Palette to execute commands, bind custom keybindings to commands, and right-click to invoke commands in Context Menus.

An extension could:

- Register and execute commands with the [vscode.commands](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API.
- Make commands available in the Command Palette with the [contributes.commands](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point.

Learn more about commands at the [Extension Guides / Command](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) topic.

## Configuration

An extension can contribute extension-specific settings with the [contributes.configuration](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point and read them using the [workspace.getConfiguration](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API.

## Keybinding

An extension can add custom keybindings. Read more in the [contributes.keybindings](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) and [Key Bindings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) topics.

## Context Menu

An extension can register custom Context Menu items that will be displayed in different parts of the VS Code UI on right-click. Read more at the [contributes.menus](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point.

## Data Storage

There are five options for storing data:

- [ExtensionContext.workspaceState](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md): A workspace storage where you can write key/value pairs. VS Code manages the storage and will restore it when the same workspace is opened again.
- [ExtensionContext.globalState](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md): A global storage where you can write key/value pairs. VS Code manages the storage and will restore it for each extension activation. You can selectively synchronize key/value pairs in global storage by setting the keys for sync using setKeysForSync method on globalState.
- [ExtensionContext.storageUri](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md): A workspace specific storage URI pointing to a local directory where your extension has read/write access. This is a good option if you need to store large files that are accessible only from the current workspace.
- [ExtensionContext.globalStorageUri](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md): A global storage URI pointing to a local directory where your extension has read/write access. This is a good option if you need to store large files that are accessible from all workspaces.
- [ExtensionContext.secrets](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md): A global storage for secrets (or any information that is sensitive) that will be encrypted. These are not synced across machines. For VS Code desktop, this leverages Electron's [safeStorage API](https://www.electronjs.org/docs/latest/api/safe-storage). For VS Code for the Web, this uses a Double Key Encryption (DKE) implementation.

The extension context is available to the activate function in the [Extension Entry File](by-subject/vscode-docs/api/vscode-docs-api-get-started-extension-anatomy.md).

## setKeysForSync example

If your extension needs to preserve some user state across different machines then provide the state to [Setting Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) using vscode.ExtensionContext.globalState.setKeysForSync.

You can use the following pattern:

```TypeScript
// on activate
const versionKey = 'shown.version';
context.globalState.setKeysForSync([versionKey]);

// later on show page
const currentVersion = context.extension.packageJSON.version;
const lastVersionShown = context.globalState.get(versionKey);
if (isHigher(currentVersion, lastVersionShown)) {
    context.globalState.update(versionKey, currentVersion);
}
```

Sharing state across machines can help avoid the problem of users seeing multiple instances of a welcome or update page, by sharing dismissed or viewed flags.
