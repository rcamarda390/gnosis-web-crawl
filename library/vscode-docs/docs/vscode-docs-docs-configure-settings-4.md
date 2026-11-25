---
title: "User and workspace settings: Settings file locations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings: Settings file locations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-5.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings: Settings file locations.

## Settings file locations

#### User settings.json location

Depending on your platform, the user settings file is located here:

* Windows %APPDATA%\Code\User\settings.json
* macOS $HOME/Library/Application\ Support/Code/User/settings.json
* Linux $HOME/.config/Code/User/settings.json

#### Workspace settings.json location

The workspace settings file is located under the .vscode folder in your root folder. When you add a Workspace Settings settings.json file to your project or source control, the settings for the project will be shared by all users of that project.

The File Explorer displaying settings.json under the .vscode folder

> [!NOTE]
> For a [Multi-root Workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md), workspace settings are located inside the workspace configuration file.

## Reset settings

You can always reset a setting to the default value by hovering over a setting to show the gear icon, clicking on the gear icon, and then selecting the Reset Setting action.

While you can reset settings individually via the Settings editor, you can reset all changed settings by opening settings.json and deleting the entries between the braces {}. Be careful since there is no way to recover your previous setting values.

## Language specific editor settings

One way to customize language-specific settings is by opening the Settings editor, pressing on the filter button, and selecting the language option to add a language filter. Alternatively, one can directly type a language filter of the form @lang:languageId into the search widget. The settings that show up will be configurable for that specific language, and will show the setting value specific to that language, if applicable.

When you modify a setting while there is a language filter in place, the setting is configured in the given scope for that language.
For example, when modifying the user-scope setting(diffEditor.codeLens) setting while there is a @lang:css filter in the search widget, the Settings editor saves the new value to the CSS-specific section of the user settings file.

Editing the CSS-specific user-scoped diffEditor.codeLens setting in the Settings editor

> [!NOTE]
> If you enter more than one language filter in the search widget, the current behavior is that only the first language filter will be used.

Another way to customize your editor by language is by running the global command Preferences: Configure Language Specific Settings (command ID: workbench.action.configureLanguageBasedSettings) from the Command Palette (kb(workbench.action.showCommands)) which opens the language picker. Select the language you want. Then, the Settings editor opens with a language filter for the selected language, which allows you to modify language-specific settings for that language. Though, if you have the setting(workbench.settings.editor) setting set to json, then the settings.json file opens with a new language entry where you can add applicable settings.

Configure language-specific settings command typed up in the Command Palette

Select the language via the dropdown:

Select language dropdown

Now you can start editing settings specifically for that language:

Settings editor showing a specific language filter
