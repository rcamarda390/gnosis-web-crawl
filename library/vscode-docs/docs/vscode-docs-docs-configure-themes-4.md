---
title: "Themes: File Icon Themes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/themes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Themes: File Icon Themes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes-3.md
---

# Themes

> Source: https://code.visualstudio.com/docs/configure/themes.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Themes: File Icon Themes.

## File Icon Themes

File icons indicate a particular file type. These icons are shown alongside the file name in the Explorer view and in tabbed headings. File Icon Themes can be contributed by extensions.

To select a different File Icon Theme:

1. Select the File > Preferences > Theme > File Icon Theme menu item, or use the Preferences: File Icon Theme command to display the File Icon Theme picker.

1. Use the kbstyle(Up) and kbstyle(Down) keys to navigate through the list and preview the icons of the theme.

1. Select the theme you want and press kbstyle(Enter).

file icon theme dropdown

By default, the Seti File Icon Theme is used and those are the icons you see in the Explorer view. VS Code remembers your File Icon Theme selection across restarts. You can disable file icons by selecting None.

VS Code ships with two file icon themes: Minimal and Seti. To install more File Icon Themes, select the Install Additional File Icon Themes item in the File Icon Theme picker, which opens the Extensions view, filtered by icon themes.

You can also browse the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode/Themes) site directly to find available themes.

The active File Icon Theme is persisted in your user [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) (keyboard shortcut kb(workbench.action.openSettings)).

```json
  // Specifies the file icon theme used in the workbench.
  "workbench.iconTheme": "vs-seti"
```

## Create your own File Icon Theme

You can create your own File Icon Theme from icons (preferably SVG), see the [File Icon Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme.md) article in our Extension API section for details.

## VS Code for the Web

VS Code for the Web provides a free, zero-install VS Code experience running entirely in your browser at [https://vscode.dev](https://vscode.dev).

You can share and experience color themes through VS Code for the Web through the URL schema: https://vscode.dev/editor/theme/<extensionId>.

For instance, you can go to [https://vscode.dev/editor/theme/sdras.night-owl](https://vscode.dev/editor/theme/sdras.night-owl) to experience the [Night Owl theme](https://marketplace.visualstudio.com/items?itemName=sdras.night-owl) without having to go through the download and install process.

You can learn more about previewing and sharing themes with in the [VS Code for the Web documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md).

## Product Icon Themes

Product Icon Themes enable you to change the icons in the VS Code user interface, other than the icons for specific file types. For example, you can modify the icons for the views in the Activity Bar, or the icons in the title bar for changing the layout.

Notice in the following image how the Activity Bar icons are updated when selecting a different Product Icon Theme.

Screenshot of the Product Icon Theme dropdown, and how the Activity Bar icons are changed.

To select a different Product Icon Theme:

1. Select the File > Preferences > Theme > Product Icon Theme menu item, or use the Preferences: Product Icon Theme command to display the Product Icon Theme picker.

1. Use the kbstyle(Up) and kbstyle(Down) keys to navigate through the list and preview the icons of the theme.

1. Select the theme you want and press kbstyle(Enter).

By default, VS Code comes with one Product Icon Theme, Default. You can select more Product Icon Themes from the Visual Studio Marketplace directly from the Product Icon Theme picker by selecting Browse Additional Product Icon Themes....

## Next steps

Themes are just one way to customize VS Code. If you'd like to learn more about VS Code customization and extensibility, try these articles:

* [Settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) -  Learn how to configure VS Code to your preferences through user and workspace settings.
* [Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) - Add extra snippets to your favorite language.
* [Extension API](https://code.visualstudio.com/api) - Learn about other ways to extend VS Code.
* [Color Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-color-theme.md) - Color Theme extension API.
* [File Icon Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme.md) - File Icon Theme extension API.
