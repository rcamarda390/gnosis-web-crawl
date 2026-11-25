---
title: "User and workspace settings: Settings precedence"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings: Settings precedence."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-7.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings: Settings precedence.

## Settings precedence

Configurations can be overridden at multiple levels by the different setting scopes. In the following list, later scopes override earlier scopes:

* Default settings - This scope represents the default unconfigured setting values.
* User settings - Apply globally to all VS Code instances.
* Remote settings - Apply to a remote machine opened by a user.
* Workspace settings - Apply to the open folder or workspace.
* Workspace Folder settings - Apply to a specific folder of a [multi-root workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md).
* Language-specific default settings - These are language-specific default values that can be contributed by extensions.
* Language-specific user settings - Same as User settings, but specific to a language.
* Language-specific remote settings - Same as Remote settings, but specific to a language.
* Language-specific workspace settings - Same as Workspace settings, but specific to a language.
* Language-specific workspace folder settings - Same as Workspace Folder settings, but specific to a language.
* Policy settings - Set by the system administrator, these values always override other setting values.

If a setting is managed by your organization, contact your administrator about changes. Administrators investigating an unexpected value can [check policy delivery and precedence](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md).

Setting values can be of various types:

* String - "files.autoSave": "afterDelay"
* Boolean - "editor.minimap.enabled": true
* Number - "files.autoSaveDelay": 1000
* Array - "editor.rulers": []
* Object - "search.exclude": { "/node_modules": true, "/bower_components": true }

## Settings precedence (cont. 1)

> [!NOTE]
> Settings like files.exclude and search.exclude use [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md) that follow your operating system's file system case sensitivity (case-insensitive on Windows/macOS, case-sensitive on Linux). Similarly, .gitignore file patterns (used with the setting(explorer.excludeGitIgnore) setting) also follow platform-specific case sensitivity rules.

Values with primitive types and Array types are overridden, meaning a configured value in a scope that takes precedence over another scope is used instead of the value in the other scope. But, values with Object types are merged.

For example, setting(workbench.colorCustomizations) takes an Object that specifies a group of UI elements and their desired colors. If your user settings set the editor backgrounds to blue and green:

```json
  "workbench.colorCustomizations": {
    "editor.background": "#000088",
    "editor.selectionBackground": "#008800"
  }
```

And your open workspace settings set the editor foreground to red:

```json
  "workbench.colorCustomizations": {
    "editor.foreground": "#880000",
    "editor.selectionBackground": "#00FF00"
  }
```

The result, when that workspace is open, is the combination of those two color customizations, as if you had specified:

```json
  "workbench.colorCustomizations": {
    "editor.background": "#000088",
    "editor.selectionBackground": "#00FF00",
    "editor.foreground": "#880000"
  }
```

If there are conflicting values, such as editor.selectionBackground in the example above, the usual override behavior occurs, with workspace values taking precedence over user values, and language-specific values taking precedence over non-language-specific values.

## Note about multiple language specific settings

If you are using multiple language-specific settings, be aware that language-specific settings are merged and precedence is set based on the full language string (for example "[typescript][javascript]") and not the individual language IDs (typescript and javascript). This means that for example, a "[typescript][javascript]" workspace setting will not override a "[javascript]" user setting.
