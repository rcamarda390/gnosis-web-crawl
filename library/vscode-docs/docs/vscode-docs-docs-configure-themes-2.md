---
title: "Themes: Workbench colors"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/themes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Themes: Workbench colors."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes-3.md
---

# Themes

> Source: https://code.visualstudio.com/docs/configure/themes.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Themes: Workbench colors.

## Workbench colors

You can customize your active color theme with the setting(workbench.colorCustomizations) and setting(editor.tokenColorCustomizations) user [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

To set the colors of VS Code UI elements such as list & trees (File Explorer, suggestions widget), diff editor, Activity Bar, notifications, scroll bar, split view, buttons, and more, use setting(workbench.colorCustomizations).

activity bar theming

You can use IntelliSense while setting setting(workbench.colorCustomizations) values or, for a list of all customizable colors, see the [Theme Color Reference](by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md).

To make customizations to a specific theme, use the following syntax:

```json
"workbench.colorCustomizations": {
    "[Monokai]": {
        "sideBar.background": "#347890"
    }
}
```

If a customization applies to more than one theme, you can name multiple themes or use * as a wildcard at the beginning and end of the name:

```json
"workbench.colorCustomizations": {
    "[Abyss][Red]": {
        "activityBar.background": "#ff0000"
    },
    "[Monokai*]": {
        "activityBar.background": "#ff0000"
    }
}
```

If a theme sets a color or border that you don't like, you can use default to set it back to the original value:

```json
  "workbench.colorCustomizations": {
      "diffEditor.removedTextBorder": "default"
  }
```

## Editor syntax highlighting

To tune the editor's syntax highlighting colors, use setting(editor.tokenColorCustomizations) in your user [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) settings.json file:

Token Color Customization

A preconfigured set of syntax tokens ('comments', 'strings', ...) is available for the most common constructs. If you want more, you can do so by directly specifying TextMate theme color rules:

Advanced Token Color Customization

> [!NOTE]
> Directly configuring TextMate rules is an advanced skill, as you need to understand how TextMate grammars work. Go to the [Color Theme guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-color-theme.md) for more information.

To customize specific themes, you can do this in one of the following ways:

```json
"editor.tokenColorCustomizations": {
    "[Monokai]": {
        "comments": "#229977"
    },
    "[*Dark*]": {
        "variables": "#229977"
    },
    "[Abyss][Red]": {
        "keywords": "#f00"
    }
}
```
