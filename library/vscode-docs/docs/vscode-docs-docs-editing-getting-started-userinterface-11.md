---
title: "User interface: Keyboard shortcuts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Keyboard shortcuts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-10.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-12.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Keyboard shortcuts.

## Keyboard shortcuts

Here are some handy keyboard shortcuts to quickly navigate between editors and editor groups.

* kb(workbench.action.nextEditor) - go to the right editor.
* kb(workbench.action.previousEditor) - go to the left editor.
* kb(workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup) - open the previous editor in the editor group's most recently used list.
* kb(workbench.action.focusFirstEditorGroup) - go to the leftmost editor group.
* kb(workbench.action.focusSecondEditorGroup) - go to the center editor group.
* kb(workbench.action.focusThirdEditorGroup) - go to the rightmost editor group.
* kb(workbench.action.closeActiveEditor) - close the active editor.
* kb(workbench.action.closeEditorsInGroup) - close all editors in the editor group.
* kb(workbench.action.closeAllEditors) - close all editors.

>If you want to modify the default keyboard shortcuts, see [Key Bindings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) for details.

## Working without tabs

If you prefer not to use tabs (tabbed headings), you can disable tabs entirely by setting setting(workbench.editor.showTabs) to single or none.

### Disable Preview mode

Without tabs, the Open Editors section of the Explorer view is a quick way to do file navigation. However, with [preview editor mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) enabled, files are not added to the Open Editors section. You can disable this feature through the setting(workbench.editor.enablePreview) and setting(workbench.editor.enablePreviewFromQuickOpen) settings.

### Use keyboard shortcuts to navigate the editor history

You can change vs for kbstyle(Ctrl+Tab) to show you a list of all opened editors from the history, independent of the active editor group.

Edit your [keyboard shortcuts](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) and add the following:

```json
{ "key": "ctrl+tab", "command": "workbench.action.openPreviousEditorFromHistory" },
{ "key": "ctrl+tab", "command": "workbench.action.quickOpenNavigateNext", "when": "inQuickOpen" },
```

### Close an entire group instead of a single editor

If you liked the behavior of VS Code closing an entire group when closing one editor, you can bind the following in your [keybindings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md).

macOS:

```json
{ "key": "cmd+w", "command": "workbench.action.closeEditorsInGroup" }
```

Windows/Linux:

```json
{ "key": "ctrl+w", "command": "workbench.action.closeEditorsInGroup" }
```

## Window management

VS Code has various options to control how VS Code windows (instances) should be opened or restored between sessions.

The settings setting(window.openFoldersInNewWindow) and setting(window.openFilesInNewWindow) are provided to configure opening new windows or reusing the last active window for files or folders and possible values are default, on and off.

If configured to be default, VS Code decides about reusing or opening a new window, based on the context from where the open request was made. Flip this to on or off to always behave the same. For example, if you feel that picking a file or folder from the File menu should always open in a new window, set this to on.

> [!NOTE]
> There are cases where this setting is ignored, such as when you use the -new-window or -reuse-window command-line option.

The setting(window.restoreWindows) setting informs VS Code about how to restore the opened windows of your previous session. By default, VS Code restores all windows you worked on during your previous session (setting: all). Change this setting to none to never reopen any windows and always start with an empty VS Code instance. Change it to one to reopen the last opened window you worked on, or to folders to only restore windows that had folders opened.

## Next steps

Now that you know the overall layout of VS Code, start to customize the editor to how you like to work by looking at the following articles:

* [Changing the theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) - Set a Color and/or File Icon Theme to your preference.
* [Using custom layouts](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md) - Learn more about VS Code's workbench and editor layout customizations.
