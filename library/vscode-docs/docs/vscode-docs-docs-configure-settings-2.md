---
title: "User and workspace settings: Settings editor"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings: Settings editor."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-3.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings: Settings editor.

## Settings editor

The Settings editor provides a graphical interface to manage both user and workspace settings. To open the Settings editor, navigate to File > Preferences > Settings. Alternately, open the Settings editor from the Command Palette (kb(workbench.action.showCommands)) with Preferences: Open Settings or use the keyboard shortcut (kb(workbench.action.openSettings)).

By default, the Settings editor opens in a [modal overlay](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) on top of the editor area. You can change this behavior with the setting(workbench.editor.useModal) setting. When you open the Settings JSON file, it opens as a regular editor tab in the main window.

When you open the Settings editor, you can search and discover the settings you are looking for. When you search using the search bar, the Settings editor filters the settings to only show those that match your criteria. This makes finding settings quick and easy.

Filtering settings by searching in the Settings editor

VS Code applies changes to settings directly as you change them. You can identify settings that you modified by the colored bar on the left of the setting, similar to modified lines in the editor.

In the example below, the Side Bar location and File Icon Theme were changed.

Modified settings in the Settings editor showing blue vertical bars to the left of them

The gear icon alongside the setting (kb(settings.action.showContextMenu)) opens a context menu with options to reset a setting to its default value, and to copy the setting ID, copy a JSON name-value pair, or copy the settings URL.

Settings edit gear context menu

## Settings editor (cont. 1)

> [!TIP]
> A settings URL enables you to navigate directly to a specific setting in the Settings editor from the browser. The URL is in the format vscode://settings/<settingName>, where <settingName> is the ID of the setting you want to navigate to. For example, to navigate to the workbench.colorTheme setting, use the URL vscode://settings/workbench.colorTheme.

## Settings groups

Settings are represented in groups, so that you can navigate to related settings quickly. There is a Commonly Used group at the top, which shows popular customization settings.

In the following example, the source control settings are focused by selecting Source Control in the tree view.

Settings editor with the Source Control section of the table of contents selected

> [!NOTE]
> VS Code extensions can also add their own custom settings, and those settings are visible under an Extensions section.

## Settings editor filters

The Settings editor search bar has several filters to make it easier to manage your settings. To the right of the search bar is a filter button with a funnel icon that provides options to easily add a filter to the search bar.

#### Modified settings

To check which settings you have configured, there is a @modified filter in the search bar. A setting shows up under this filter if its value differs from the default value, or if its value is explicitly set in the respective settings JSON file.

This filter can be useful if you have forgotten whether you configured a setting, or if the editor is not behaving as you expect because you accidentally configured a setting.

Settings editor with @modified filter showing changed settings

#### Other filters

There are several other handy filters to help with searching through settings. Type the @ symbol in the search bar to discover the different filters.

Setting editor @ tag filter dropdown

Here are some of the filters available:
