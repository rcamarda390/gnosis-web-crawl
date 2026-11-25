---
title: "User and workspace settings: Language specific editor settings (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings: Language specific editor settings (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-6.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings: Language specific editor settings (cont. 1).

## Language specific editor settings (cont. 1)

Or, if setting(workbench.settings.editor) is set to json, now you can start adding language-specific settings to your user settings:

Suggestions for language-specific settings shown in the settings JSON file

If you have a file open and you want to customize the editor for this file type, select the Language Mode in the Status Bar to the bottom-right of the VS Code window. This opens the Language Mode picker with an option Configure 'language_name' language based settings. Selecting this opens your user settings.json with the language entry where you can add applicable settings.

Language-specific editor settings always override non-language-specific editor settings, even if the non-language-specific setting
has a narrower scope. For example, language-specific user settings override non-language-specific workspace settings.

You can scope language-specific settings to the workspace by placing them in the workspace settings just like other settings. If you have settings defined for the same language in both user and workspace scopes, then they are merged by giving precedence to the ones defined in the workspace.

The following example can be pasted into a settings JSON file to customize editor settings for the typescript and markdown language modes.

```json
{
  "[typescript]": {
    "editor.formatOnSave": true,
    "editor.formatOnPaste": true
  },
  "[markdown]": {
    "editor.formatOnSave": true,
    "editor.wordWrap": "on",
    "editor.renderWhitespace": "all",
    "editor.acceptSuggestionOnEnter": "off"
  }
}
```

You can use IntelliSense in settings.json to help you find language-specific settings. All editor settings and some non-editor settings are supported. Some languages have default language-specific settings already set, which you can review in defaultSettings.json by running the Preferences: Open Default Settings command.

## Multiple language-specific editor settings

You can configure language specific editor settings for multiple languages at once. The following example shows how you can customize settings for javascript and typescript languages together in your settings.json file:

```json
"[javascript][typescript]": {
  "editor.maxTokenizationLineLength": 2500
}
```

If a setting is configured in both a single-language block and a multiple-language block, the single-language value takes precedence. This precedence is applied before the normal setting scope precedence rules.

## Profile settings

You can use [profiles in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) to create sets of customizations and quickly switch between them. For example, they are a great way to customize VS Code for a specific programming language.

When you switch to a profile, the user settings are scoped to only that profile. When you switch to another profile, the user settings of that other profile are applied. This way, you can have different settings for different profiles.

The user settings JSON file for a profile is located in the following directory:

* Windows %APPDATA%\Code\User\profiles\<profile ID>\settings.json
* macOS $HOME/Library/Application\ Support/Code/User/profiles/<profile ID>/settings.json
* Linux $HOME/.config/Code/User/profiles/<profile ID>/settings.json

The <profile ID> is the unique identifier of the profile. For each profile that overrides settings, there will be a corresponding profile settings file.

> [!NOTE]
> The settings.json file for a profile is only created when you modify a setting for that profile.

When you're using a non-default profile, you can access the settings.json file that is associated with the default profile by using the Preferences: Open Application Settings (JSON) command in the Command Palette (kb(workbench.action.showCommands)).
