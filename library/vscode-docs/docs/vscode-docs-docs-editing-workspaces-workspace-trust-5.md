---
title: "Workspace Trust: Enabling extensions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Workspace Trust: Enabling extensions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust-6.md
---

# Workspace Trust

> Source: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workspace Trust: Enabling extensions.

## Enabling extensions

What happens if you want to use Restricted Mode but your favorite extension doesn't support Workspace Trust? This can happen if an extension, while useful and functional, isn't being actively maintained and hasn't declared their Workspace Trust support. To handle this scenario, you can override the extension's trust state with the setting(extensions.supportUntrustedWorkspaces) setting.

> [!IMPORTANT]
> Be careful with overriding an extension's Workspace Trust support. It's possible that the extension author has a good reason for disabling their extension in Restricted Mode. If in doubt, reach out to the extension author or review recent changelogs to get more context.

In the Settings editor (kb(workbench.action.openSettings)), you can override the Workspace Trust for individual extensions via the Extensions: Support Untrusted Workspaces setting (setting(extensions.supportUntrustedWorkspaces)).

Extension support

Select the Edit in settings.json link to manage the list of extension IDs and their support status and version. You can select any of your installed extensions via IntelliSense suggestions.

Below you can see a settings.json entry for the Prettier extension.

```json
  "extensions.supportUntrustedWorkspaces": {
    "esbenp.prettier-vscode": {
      "supported": true,
      "version": "6.4.0"
    },
  },
```

You can either enable or disable Workspace Trust support with the supported attribute. The version attribute specifies the exact extension version applicable and you can remove the version field if you want to set the state for all versions.

If you'd like to learn more about how extension authors evaluate and determine which features to limit in Restricted Mode, you can read the [Workspace Trust Extension Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md).

## Opening untrusted files

If you open a file that is located outside of a trusted folder, VS Code detects that the file comes from somewhere outside the folder root and prompts you with the option to continue to open the file or open the file in a new window in Restricted Mode. Opening in Restricted Mode is the safest option and you can always reopen the file in your original VS Code window once you determine the file is trustworthy.

Untrusted files dialog

If you would prefer to not be prompted when opening files from outside trusted workspaces, you can set setting(security.workspace.trust.untrustedFiles) to open. You can also set setting(security.workspace.trust.untrustedFiles) to newWindow to always create a new window in Restricted Mode. Checking the Remember my decision for all workspaces option in the untrusted files dialog applies your choice to the setting(security.workspace.trust.untrustedFiles) user setting.

## Opening untrusted folders

When working with [multi-root workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) with multiple folders, if you try to add a new folder to a trusted multi-root workspace, you are prompted to decide if you trust the files in that folder or if not, the entire workspace will switch to Restricted Mode.

Untrusted folder dialog

## Empty windows (no open folder)

By default, if you open a new VS Code window (instance) without opening a folder or workspace, VS Code runs the window with full trust. All installed extensions are enabled and you can use the empty window without restrictions.

When you open a file, you are prompted whether you want to open an untrusted file, since there is no folder to parent it.

You can switch an empty window to Restricted Mode by using the Workspace Trust editor (select Workspaces: Manage Workspace Trust in the Command Palette), and then selecting Don't Trust. The empty window remains in Restricted Mode for your current session but reverts back to trusted if you restart or create a new window.

If you want all empty windows to be in Restricted Mode, you can set setting(security.workspace.trust.emptyWindow) to false.
