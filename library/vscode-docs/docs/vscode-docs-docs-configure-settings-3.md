---
title: "User and workspace settings: Settings editor filters (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings: Settings editor filters (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-4.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings: Settings editor filters (cont. 1).

## Settings editor filters (cont. 1)

* @ext: settings specific to an extension. You provide the extension ID such as @ext:ms-python.python.
* @feature: settings specific to a Features subgroup. For example, @feature:explorer shows settings of the File Explorer.
* @haspolicy: settings that are controlled by your [organization](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).
* @id: find a setting based on the setting ID. For example, @id:workbench.activityBar.visible.
* @lang: apply a language filter based on a language ID. For example, @lang:typescript. See Language-specific editor settings for more details.
* @tag: settings specific to a system of VS Code. For example, @tag:workspaceTrust for settings related to [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md), @tag:accessibility for settings related to accessibility, or @tag:advanced for advanced VS Code settings. Advanced settings are intended for specialized scenarios. By default, advanced settings are hidden from search results unless you use the @tag:advanced filter. To always show advanced settings in the Settings editor, enable setting(workbench.settings.alwaysShowAdvancedSettings).

The search bar remembers your settings search queries and supports undo or redo (kb(undo)/kb(redo)). You can quickly clear a search term or filter with the Clear Settings Search Input button at the right of the search bar.

Clear Settings Search Input button in the right of the Settings editor

## Extension settings

Installed VS Code extensions can also contribute their own settings, which you can review under the Extensions section of the Settings editor.

C++ extension settings in the Settings editor

You can also review an extension's settings from the Extensions view (kb(workbench.view.extensions)) by selecting the extension and reviewing the Feature Contributions tab.

Python extension Settings list under Feature Contributions tab

Extension authors can learn more about adding custom settings in the [configuration contribution point documentation](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md).

## Settings JSON file

VS Code stores setting values in a settings.json file. The Settings editor is the user interface that enables you to review and modify setting values that are stored in a settings.json file.

You can also review and edit the settings.json file directly by opening it in the editor with the Preferences: Open User Settings (JSON) or Preferences: Open Workspace Settings (JSON) command in the Command Palette (kb(workbench.action.showCommands)).

Settings are written as JSON by specifying the setting ID and value. You can quickly copy the corresponding JSON name-value pair for a setting by selecting the setting's gear icon in the Settings editor, and then selecting the Copy Setting as JSON action.

User settings.json open in the editor

The settings.json file has full IntelliSense with smart completions for settings and values and description hovers. Errors due to incorrect setting names or JSON formatting are also highlighted.

IntelliSense for settings.json open in the editor

Some settings can only be edited in settings.json such as Workbench: Color Customizations and show an Edit in settings.json link in the Settings editor.

Workbench: Color Customizations setting with Edit in settings.json link

> [!TIP]
> If you prefer to always work directly with settings.json, you can set setting(workbench.settings.editor) to json. Then, File > Preferences > Settings and the keybinding kb(workbench.action.openSettings) always open the settings.json file and not the Setting editor UI.
