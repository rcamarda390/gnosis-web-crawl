---
title: "Themes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/themes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Themes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes-2.md
---

# Themes

> Source: https://code.visualstudio.com/docs/configure/themes.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Themes.

## Color Themes

Color themes enable you to modify the colors in the Visual Studio Code user interface to match your preferences and work environment. A Color Theme affects both the VS Code user interface elements and the editor highlighting colors.

Preview themes from the Command Palette

To select a different Color Theme:

1. Select the File > Preferences > Theme > Color Theme menu item, or use the Preferences: Color Theme command (kb(workbench.action.selectTheme)) to display the Color Theme picker.

1. Use the kbstyle(Up) and kbstyle(Down) keys to navigate through the list and preview the colors of the theme.

1. Select the theme you want and press kbstyle(Enter).

The active color theme is stored in your user [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) (keyboard shortcut kb(workbench.action.openSettings)).

```json
  // Specifies the color theme used in the workbench.
  "workbench.colorTheme": "Solarized Dark"
```

> [!TIP]
> By default, the theme is stored in your user settings and applies globally to all workspaces. You can also configure a workspace-specific theme. To do so, set a theme in the Workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).
>
> Screenshot of Settings editor to set a workspace-specific Color Theme.

## Color Themes from the Marketplace

There are several out-of-the-box color themes in VS Code for you to try. Many more themes have been uploaded to the VS Code [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) by the community.

You can select Color Themes from the Visual Studio Marketplace directly from the Color Theme picker by selecting Browse Additional Color Themes....

Screenshot of Color Theme picker, highlighting the option to browse themes from the Visual Studio Marketplace.

Alternately, you can search for themes in the Extensions view (kb(workbench.view.extensions)) search box by using the @category:"themes" filter.

Searching for themes in the Extensions view

## Automatically switch based on OS color scheme

Windows and macOS support light and dark color schemes. There is a setting, setting(window.autoDetectColorScheme), that instructs VS Code to listen to changes to the OS's color scheme and switch to a matching theme accordingly.

Similarly, you can use the setting(window.autoDetectHighContrast) setting to automatically detect if the OS switched to a high-contrast color scheme.

To customize the themes that are used when a color scheme changes, you can set the preferred light, dark, and high contrast themes in the Settings editor:

* Workbench: Preferred Dark Color Theme - defaults to Dark Modern
* Workbench: Preferred Light Color Theme - defaults to Light Modern
* Workbench: Preferred High Contrast Color Theme - defaults to Dark High Contrast
* Workbench: Preferred High Contrast Light Color Theme - defaults to Light High Contrast

Settings editor filtered on the preferred color themes settings
