---
title: "Tutorial: Get started with Visual Studio Code: Preview the app in the integrated browser"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Get started with Visual Studio Code: Preview the app in the integrated browser."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-5.md
---

# Tutorial: Get started with Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Get started with Visual Studio Code: Preview the app in the integrated browser.

## Preview the app in the integrated browser

The built-in [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) opens local HTML files directly in VS Code. You don't need an extension, development server, or external browser to preview this app.

1. In the Explorer view, right-click index.html, and then select Open in Integrated Browser.

    The app opens in an integrated browser tab.

Screenshot of the completed recipe app in the integrated browser

1. Check the app manually:

    * Add a recipe with a name and description, and confirm that it appears in the list.
    * Select Delete, and confirm that the recipe disappears.
    * Try to submit an empty field, and confirm that the browser asks you to complete it.
    * Enter only spaces in a field, and confirm that the browser asks for a non-space character.
    * Enter <b>Soup</b> as a recipe name, and confirm that the app displays the characters as text rather than formatting them as HTML.

1. In index.html, change My recipes to Favorite recipes, and then save the file.

    Check that the browser shows the new heading. If it hasn't reloaded automatically, select Reload in the browser toolbar. This small edit demonstrates the edit, save, and review cycle you use throughout VS Code.

## Explore extensions (optional)

Extensions add languages, debuggers, and other tools to VS Code. You don't need to install any extensions for this sample, but you can explore tools for other projects:

1. Select the Extensions view in the Activity Bar.

1. Search for a language or tool, and then select an extension to read its features and requirements.

Learn more about [finding and managing extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extensions.md).

## Configure VS Code settings

You can customize VS Code in the Settings editor or by editing the settings.json file.

1. Open the Settings editor with kb(workbench.action.openSettings). You can also select File > Preferences > Settings.

Screenshot showing the Settings editor.

1. Use the search box to find Auto Save, and then choose a value from the dropdown.

Screenshot showing the Auto Save dropdown in the Settings editor.

    VS Code applies setting changes immediately. When you next modify a workspace file, the selected Auto Save behavior applies.

1. Select the gear icon next to the setting, and then select Reset Setting to restore its default value.

Screenshot showing the reset action for a setting.

    > [!TIP]
    > Enter @modified in the search box or select the Modified filter to find changed settings.

1. Use the User and Workspace tabs to switch between setting scopes.

    User settings apply to all your workspaces. Workspace settings apply only to the current workspace and override User settings. Learn more about [settings in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Save your work with source control

Visual Studio Code includes built-in support for Git source control. Before you continue, make sure you completed the [Git installation and author setup prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md). Git uses the configured name and email address to identify the author of the commit.

1. Select the Source Control view in the Activity Bar.

Screenshot showing the Source Control view and its Activity Bar item.

1. Select Initialize Repository to create a Git repository in the vscode101 workspace.

Screenshot showing the Initialize Repository button in the Source Control view.

    Because you created vscode101 outside an existing repository, this repository contains only the tutorial files.

1. Review the files in Changes. Hover over each file and select + to stage it.

Screenshot showing changed files in the Source Control view.

    > [!TIP]
    > To stage all files, hover over Changes and select Stage All Changes.

1. Enter Add recipe list app as the commit message, and then select Commit.

Screenshot showing a commit message in the Source Control view.

    > [!TIP]
    > Select Graph in the Source Control view to view your repository's commit history.

Learn more about [source control in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview.md).
