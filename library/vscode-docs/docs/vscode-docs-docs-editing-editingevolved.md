---
title: "Code Navigation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/editingevolved.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Code Navigation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved-2.md
---

# Code Navigation

> Source: https://code.visualstudio.com/docs/editing/editingevolved.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Code Navigation.

Visual Studio Code has a high productivity code editor which, when combined with programming language services, gives you the power of an IDE and the speed of a text editor. In this topic, we'll first describe VS Code's language intelligence features (suggestions, parameter hints, smart code navigation) and then show the power of the core text editor.

## Quick file navigation

>Tip: You can open any file by its name when you type kb(workbench.action.quickOpen) (Quick Open).

The Explorer is great for navigating between files when you are exploring a project. However, when you are working on a task, you will find yourself quickly jumping between the same set of files. VS Code provides two powerful commands to navigate in and across files with easy-to-use keyboard shortcuts.

Hold kbstyle(Ctrl) and press kbstyle(Tab) to view a list of all files open in an editor group. To open one of these files, use kbstyle(Tab) again to pick the file you want to navigate to, then release kbstyle(Ctrl) to open it.

Quick Navigation

Alternatively, you can use kb(workbench.action.navigateBack) and kb(workbench.action.navigateForward) to navigate between files and edit locations. If you are jumping around between different lines of the same file, these shortcuts allow you to navigate between those locations easily.

## Breadcrumbs

The editor has a navigation bar above its contents called [Breadcrumbs](https://en.wikipedia.org/wiki/Breadcrumb_(navigation)). It shows the current location and allows you to quickly navigate between folders, files, and symbols.

Breadcrumbs

Breadcrumbs always show the file path and, with the help of language extensions, the symbol path up to the cursor position. The symbols shown are the same as in Outline view and Go to Symbol.

Selecting a breadcrumb in the path displays a dropdown with that level's siblings so you can quickly navigate to other folders and files.

breadcrumb folder dropdown

If the current file type has language support for symbols, you will see the current symbol path and a dropdown of other symbols at the same level and below.

breadcrumb symbol dropdown

You can turn off breadcrumbs with the View > Show Breadcrumbs toggle or with the setting(breadcrumbs.enabled) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Breadcrumb customization

The appearance of breadcrumbs can be customized. If you have very long paths or are only interested in either file paths or symbols paths, you can use the setting(breadcrumbs.filePath) and setting(breadcrumbs.symbolPath) settings. Both support on, off, and last and they define if or what part of the path you see. By default, breadcrumbs show file and symbol icons to the left of the breadcrumb but you can remove the icons by setting setting(breadcrumbs.icons) to false.

## Symbol order in Breadcrumbs

You can control how symbols are ordered in the Breadcrumbs dropdown with the setting(breadcrumbs.symbolSortOrder) settings.

Allowed values are:

* position - position in the file (default)
* name - alphabetical order
* type - symbol type order

## Breadcrumb path copying

You can copy the full breadcrumb path by right-clicking on the editor tab and selecting Copy Breadcrumbs Path. This will copy the full path including file and symbol names to the clipboard.

You can configure the symbol path separator with the setting(breadcrumbs.symbolPathSeparator) setting. The default value is ..
